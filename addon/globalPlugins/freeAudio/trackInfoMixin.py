# -*- coding: utf-8 -*-
# freeAudio - "What's playing" announcements, station details dialog,
# track-info clipboard/recognition, and the ICY metadata polling loop
#
# Extracted from GlobalPlugin in __init__.py. Mixed into GlobalPlugin, so
# `self` here is a GlobalPlugin instance - self._player, self._recorder,
# self._icy_poll_stop, and helper methods defined elsewhere on GlobalPlugin
# (e.g. self._check_internet, self._open_dialog) are used as normal
# instance attributes/methods via the class's MRO, no import needed for
# those.
#
# _stop_from_dialog lives here too even though it duplicates script_stop's
# logic (PlaybackCoreMixin) - it sits right next to _whats_playing_from_dialog
# and _announce_now in the original file because all three are F2/F8
# dialog-key callbacks (radioDialog.py calls them via self._plugin.<name>),
# and moving it elsewhere would just split one contiguous, cohesive unit for
# no benefit - self resolves it the same regardless of which mixin holds it.
#
# NOTE: every script here with a default gesture= must also be listed in
# GlobalPlugin's __gestures dict in __init__.py (see the __gestures
# comment there for why). Only script_whatsPlaying has one; the others in
# this file are deliberately unbound (see their descriptions).

import locale
import logging
import os
import tempfile
import threading
import config
import gui
import ui
import wx
from scriptHandler import script, getLastScriptRepeatCount

import addonHandler
addonHandler.initTranslation()
_tr = globals()["_"]
_ = _tr
del _tr

from . import _notify, _speak_on_demand, _format_duration, _sapi5_speak
from .radioPlayer import _is_seekable_media
from .playbackCoreMixin import _is_unsplit_book, _virtual_part_count, _virtual_part_index

log = logging.getLogger(__name__)


def _format_file_size(num_bytes):
	"""Human-readable file size for the jukebox "Track details" block
	(_build_jukebox_details()) - B/KB/MB/GB, one decimal place above KB.
	No locale-specific thousands separators; this mirrors the plain
	"%d kbps"-style formatting the rest of this file's details rows use."""
	num_bytes = float(num_bytes)
	for unit in ("B", "KB", "MB", "GB"):
		if num_bytes < 1024.0 or unit == "GB":
			return "%d %s" % (num_bytes, unit) if unit == "B" else locale.format_string("%.1f %s", (num_bytes, unit))
		num_bytes /= 1024.0


def _station_language_text(s):
	"""Localized language name(s) from Radio Browser's ISO codes, else the raw text."""
	raw = (s.get("language", "") or "").strip()
	codes = [c.strip() for c in (s.get("languagecodes", "") or "").split(",") if c.strip()]
	if codes:
		try:
			import languageHandler
			names = [languageHandler.getLanguageDescription(c) or "" for c in codes]
			names = [n for n in names if n]
			if names:
				return ", ".join(names)
		except Exception:
			pass
	return raw


class TrackInfoMixin:
	"""'What's playing' announcements (Ctrl+Win+I, 1x/2x/3x/4x press),
	station-details dialog and clipboard/recognition actions, their F2/F8
	dialog-callback equivalents, and the background ICY metadata poll loop
	that drives track-change announcements and song-capture auto-stop."""

	def _start_music_recognition(self, stream_url):
		"""
		Start music recognition via Shazam in a background thread.
		The result is announced via NVDA and copied to the clipboard.
		Concurrent call protection is handled in the musicRecognizer module.
		"""
		from . import musicRecognizer
		dll_dir     = os.path.dirname(os.path.abspath(__file__))
		ffmpeg_path = config.conf["freeAudio"].get("ffmpeg_path", "").strip() \
		              or os.path.join(dll_dir, "ffmpeg.exe")

		# Try to pull a short snippet of "what's airing right now" out of the
		# player's own time-shift buffer instead of opening a second
		# connection to stream_url. Some stations serve a freshly-inserted
		# ad to every brand-new connection, so a second connection made just
		# for recognition would sample that ad instead of the actual track -
		# even though the main playback connection is already well past it.
		#
		# Recognition must look at what the listener is actually hearing, not
		# always at the live edge or the start of a file:
		#   - podcast/audio book/jukebox: sample from the current playback
		#     position (start_offset);
		#   - live station currently rewound in the time-shift buffer: cut the
		#     snippet at the playback position inside that buffer.
		local_snippet = None
		start_offset = 0.0
		seekable = False
		seek_pos = None   # (position, length) while time-shifted
		try:
			station = self._player.get_current_station()
			ok, pos, length = self._player.get_playback_position()
			seekable = _is_seekable_media(station)
			if ok and seekable:
				if pos > 1.0:
					# Keep a full sample window before the end of the file.
					start_offset = max(0.0, min(pos, length - 14.0)) if length > 0 else pos
			elif ok and length > 0 and self._player.is_timeshifted():
				seek_pos = (pos, length)
		except Exception:
			log.warning("freeAudio: could not read the playback position for recognition", exc_info=True)
		try:
			buf = self._player.get_timeshift_buffer()
		except Exception:
			buf = None
		if buf is not None and not seekable and buf.is_active() and buf.is_tail_safe():
			try:
				fd, snippet_path = tempfile.mkstemp(prefix="freeAudio_recognize_", suffix=".buf")
				os.close(fd)
				if seek_pos is not None:
					extracted = buf.extract_snippet_at(seek_pos[0], seek_pos[1], 18, snippet_path)
				else:
					extracted = False
				if not extracted:
					extracted = buf.extract_recent_snippet(18, snippet_path)
				if extracted:
					local_snippet = snippet_path
				else:
					try:
						os.remove(snippet_path)
					except OSError:
						pass
			except Exception:
				log.warning("freeAudio: could not extract recognition snippet from time-shift buffer", exc_info=True)

		def _on_result(result):
			if result.success:
				label = result.full_label()
				wx.CallAfter(self._copy_to_clipboard, label)
			else:
				# Translators: Spoken when Shazam music recognition finishes without a match; %s is the specific reason from musicRecognizer.py (e.g. "Song not recognized").
				wx.CallAfter(
					ui.message,
					_("Recognition failed: %s") % result.error_msg,
				)
			if local_snippet:
				try:
					os.remove(local_snippet)
				except OSError:
					pass

		musicRecognizer.recognize_async(stream_url, ffmpeg_path, "", _on_result, local_file=local_snippet,
			start_offset=start_offset)

	def _position_suffix(self):
		"""". 5 / 20" (a favourite: ". Rock, 5 / 20") for the end of a
		What's Playing announcement, or "" when the position is not known.
		Never raises - an announcement must not fail over this."""
		try:
			text = self._list_position_text()
		except Exception:
			log.debug("freeAudio: could not work out the list position", exc_info=True)
			return ""
		return ". " + text if text else ""

	def _list_position_text(self):
		"""Position of the playing item in the list that F3/F4 moves through:
		the station list (for a favourite, its category), the podcast's
		episodes, the audio book's parts, the jukebox folder's tracks.
		Matches the _nav_* lookups in playbackCoreMixin."""
		station = self._player.get_current_station() or {}
		kind = station.get("media_kind")
		if kind == "podcast":
			mgr = self._nav_podcast_manager()
			feed = self._nav_current_podcast_feed(mgr, station)
			episodes = list(feed.episodes) if feed else []
			keys = {k for k in (station.get("url"), station.get("podcast_resume_key")) if k}
			idx = next((i for i, ep in enumerate(episodes) if ep.url in keys), -1)
			total = len(episodes)
			# A feed with numbered episodes: the episode's own number in
			# the feed, the same number the command layer asks for when
			# one is typed - not its place in the list. The total is the
			# highest number. Unnumbered feeds use the list position.
			if 0 <= idx < total:
				try:
					numbers = [int(ep.number) for ep in episodes if ep.number is not None]
					number = int(episodes[idx].number) if episodes[idx].number is not None else None
				except (TypeError, ValueError):
					numbers, number = [], None
				if number is not None and numbers:
					return "%d / %d" % (number, max(numbers))
		elif kind == "audiobook":
			if _is_unsplit_book(station):
				# One file: its 30-minute parts.
				state = self._virtual_part_position()
				if state is None:
					return ""
				idx = _virtual_part_index(state[0])
				total = _virtual_part_count(state[1])
				if total <= 1:
					return ""
			else:
				idx = station.get("getem_chapter_index")
				total = station.get("audiobook_chapter_count") or 0
				if not isinstance(idx, int):
					return ""
		elif kind == "jukebox":
			folder = station.get("jukebox_folder_path")
			if not folder:
				return ""
			from . import jukebox
			entry = next((e for e in jukebox.JukeboxManager().get_entries() if e.path == folder), None)
			idx = station.get("jukebox_track_index")
			if entry is None or not isinstance(idx, int):
				return ""
			total = len(entry.tracks())
		else:
			from .favoriteCategories import ALL, station_key
			key = station_key(station)
			if not key:
				return ""
			cats = self._manager.favorite_categories
			# The selected category first; a favourite that is not in it is
			# counted in the list of all favourites. The category name is
			# only spoken when the user has created categories.
			for cid in dict.fromkeys((cats.selected, ALL)):
				keys = [station_key(s) for s in cats.stations(cid)]
				if key in keys:
					text = "%d / %d" % (keys.index(key) + 1, len(keys))
					if len(cats.categories()) > 1:
						name = _("All") if cid == ALL else cats.name(cid)
						text = "%s, %s" % (name, text)
					return text
			stations = list(self._stations or [])
			idx = next((i for i, st in enumerate(stations) if station_key(st) == key), -1)
			total = len(stations)
		if idx < 0 or idx >= total:
			return ""
		return "%d / %d" % (idx + 1, total)

	def _current_name_with_jukebox_entry(self):
		"""Name of what is playing, for spoken announcements. Podcast and
		audio book names already carry the feed/book ("Feed \u2014 Episode");
		a jukebox track played from a folder entry gets the same treatment:
		"Entry \u2014 Track". The entry is looked up from the station dict's
		jukebox_folder_path, so this also works when the track was reached
		by auto-advance. Anything else is returned unchanged."""
		name = self._player.get_current_name()
		station = self._player.get_current_station() or {}
		folder = station.get("jukebox_folder_path")
		if station.get("media_kind") != "jukebox" or not folder:
			return name
		try:
			from . import jukebox
			for entry in jukebox.JukeboxManager().get_entries():
				if entry.path == folder:
					if entry.title and entry.title != name:
						return "%s \u2014 %s" % (entry.title, name)
					break
		except Exception:
			log.warning("freeAudio: could not look up the jukebox entry title", exc_info=True)
		return name

	@script(
		# Translators: Name of an NVDA command (Ctrl+Win+I); its behaviour escalates with repeated presses as the description itself explains.
		description=_("Announce currently playing station. Press twice for full details, three times to copy track info, four times to force music recognition."),
		category=_("freeAudio"),
		gesture="kb:control+windows+i",
		speakOnDemand=True,
	)
	def script_whatsPlaying(self, gesture):
		active_sched = self._recorder.get_active_scheduled()

		if not self._player.has_media():
			# Radio inactive but a scheduled recording may still be running.
			# These run from the main thread so _speak_on_demand can be called directly.
			if active_sched:
				# Translators: First line of the What's Playing announcement when nothing is playing but one or more scheduled recordings are still running silently in the background; station names are appended after it, joined with two spaces.
				parts = [_("Radio inactive. Active scheduled recordings:")]
				for sched_rec in active_sched:
					parts.append(sched_rec.station.get("name", "").strip())
				_speak_on_demand("  ".join(parts))
			else:
				# Translators: Spoken by What's Playing when nothing is playing and no scheduled recording is active either.
				_speak_on_demand(_("freeAudio is not active"))
			return
		name = self._current_name_with_jukebox_entry()
		repeat = getLastScriptRepeatCount()

		if repeat == 0:
			if self._player.is_playing():
				# Generate a new token on each call; the thread only speaks
				# if its own token is still current (i.e. no second press arrived).
				import time as _time
				token = _time.monotonic()
				self._whats_playing_token = token

				def _announce(tok=token):
					from . import radioPlayer as _rp
					icy = self._player.get_icy_title()
					if not icy:
						url = (
							getattr(self._player, "_current_url_resolved", None)
							or getattr(self._player, "_current_url", None)
						)
						if url:
							icy = _rp._read_icy_title_via_playlist(url)
					# If token changed, a second (or later) press arrived — abort.
					if getattr(self, "_whats_playing_token", None) != tok:
						return
					if icy:
						# Translators: Announcement spoken by Ctrl+Win+I (What's Playing) when the station provides an ICY track title; %(station)s is the station name, %(track)s the current track.
						msg = _("Playing: %(station)s — %(track)s") % {
							"station": name, "track": icy
						}
					else:
						# Translators: Same What's Playing announcement, used when no ICY track title is available - just the station name.
						msg = _("Playing: %s") % name
					# Podcast: append elapsed/remaining time.
					station = self._player.get_current_station()
					if _is_seekable_media(station):
						ok, pos, length = self._player.get_playback_position()
						if ok and length > 0:
							# Translators: Appended to the What's Playing announcement for a podcast/audiobook; same elapsed/remaining wording as TimeshiftMixin._announce_seek_position().
							msg += ". " + _("%(elapsed)s elapsed, %(remaining)s remaining") % {
								"elapsed": _format_duration(pos),
								"remaining": _format_duration(max(0.0, length - pos)),
							}
					msg += self._position_suffix()
					# Announce instant recording if active
					if self._recorder.is_recording():
						rec_name = self._recorder.get_station_name()
						# Translators: Appended to the What's Playing announcement when an instant recording is currently active; %s is the station being recorded.
						msg += ". " + _("Recording: %s") % rec_name
					# Announce active scheduled recordings
					active_sched = self._recorder.get_active_scheduled()
					for sched_rec in active_sched:
						sched_name = sched_rec.station.get("name", "").strip()
						# Translators: Appended to the What's Playing announcement for each active scheduled recording; %s is that recording's station name.
						msg += ". " + _("Scheduled recording: %s") % sched_name
					# Use _speak_on_demand so the message is announced even when
					# NVDA's speech mode is set to 'on demand'.
					wx.CallAfter(_speak_on_demand, msg)
				threading.Thread(target=_announce, daemon=True).start()
			else:
				# Translators: What's Playing announcement when playback is paused rather than actively playing; %s is the station/track name.
				msg = _("Paused: %s") % name
				# Podcast: append elapsed/remaining time even when paused
				station = self._player.get_current_station()
				if _is_seekable_media(station):
					ok, pos, length = self._player.get_playback_position()
					if not ok or pos <= 0.0:
						# Fallback to saved position if live player handle is closed
						url = station.get("url")
						pos = self._player.get_podcast_position(url)
						length = getattr(station, "duration_seconds", 0) or 0
						ok = pos > 0.0
					if ok and pos > 0.0:
						if length > 0:
							# Translators: Same elapsed/remaining wording as the playing-state announcement, appended here when paused with a known total length.
							msg += ". " + _("%(elapsed)s elapsed, %(remaining)s remaining") % {
								"elapsed": _format_duration(pos),
								"remaining": _format_duration(max(0.0, length - pos)),
							}
						else:
							# Translators: Same elapsed-only wording as _announce_seek_position()'s no-length case, appended here when paused with an unknown total length.
							msg += ". " + _("%(elapsed)s elapsed") % {"elapsed": _format_duration(pos)}

				msg += self._position_suffix()
				# Announce instant recording even while paused
				if self._recorder.is_recording():
					rec_name = self._recorder.get_station_name()
					# Translators: Same active-recording announcement as the playing-state case, appended here when paused.
					msg += ". " + _("Recording: %s") % rec_name
				# Announce active scheduled recordings
				active_sched = self._recorder.get_active_scheduled()
				for sched_rec in active_sched:
					sched_name = sched_rec.station.get("name", "").strip()
					# Translators: Same active-scheduled-recording announcement as the playing-state case, appended here when paused.
					msg += ". " + _("Scheduled recording: %s") % sched_name
				# Paused state is reported from the main thread, so call
				# _speak_on_demand directly (no wx.CallAfter needed here).
				_speak_on_demand(msg)

		elif repeat == 1:
			# Second press: cancel single-press thread.
			# Delay dialog open; a third press can cancel via CallLater.
			self._whats_playing_token = None
			old_dlg_timer = getattr(self, "_whats_playing_dlg_timer", None)
			if old_dlg_timer:
				old_dlg_timer.Stop()
			def _open_dialog():
				self._whats_playing_dlg_timer = None
				if not getattr(self, "_whats_playing_dialog_open", False):
					self._whats_playing_dialog_open = True
					self._show_station_details_dialog()
			self._whats_playing_dlg_timer = wx.CallLater(350, _open_dialog)

		elif repeat == 2:
			# Third press: cancel dialog timer.
			# If ICY metadata is available → copy to clipboard; otherwise start Shazam recognition.
			import time as _time
			token = _time.monotonic()
			self._whats_playing_token = token
			dlg_timer = getattr(self, "_whats_playing_dlg_timer", None)
			if dlg_timer:
				dlg_timer.Stop()
				self._whats_playing_dlg_timer = None
			def _copy_or_recognize(tok=token):
				from . import radioPlayer as _rp
				icy = self._player.get_icy_title()
				if not icy:
					url = (
						getattr(self._player, "_current_url_resolved", None)
						or getattr(self._player, "_current_url", None)
					)
					if url:
						icy = _rp._read_icy_title_via_playlist(url)

				# If 4× pressed, token has changed — cancel transaction
				if getattr(self, "_whats_playing_token", None) != tok:
					return

				if icy:
					# ICY info available — copy to clipboard
					wx.CallAfter(self._copy_to_clipboard, icy)
				else:
					# No ICY metadata — try Shazam recognition
					stream_url = (
						getattr(self._player, "_current_url_resolved", None)
						or getattr(self._player, "_current_url", None)
					)
					if not stream_url:
						# Translators: Spoken by the triple-press (copy/recognize) action when there is no ICY metadata and no stream URL either, so nothing at all can be identified.
						wx.CallAfter(_speak_on_demand, _("No track info available"))
						return
					wx.CallAfter(
						_speak_on_demand,
						# Translators: Spoken by the triple-press action before kicking off Shazam recognition, since no ICY track title was available to just copy.
						_("No track metadata found. Starting music recognition…"),
					)
					self._start_music_recognition(stream_url)

			threading.Thread(target=_copy_or_recognize, daemon=True).start()

		elif repeat == 3:
			# Fourth press: force Shazam recognition regardless of ICY metadata.
			self._whats_playing_token = None
			dlg_timer = getattr(self, "_whats_playing_dlg_timer", None)
			if dlg_timer:
				dlg_timer.Stop()
				self._whats_playing_dlg_timer = None
			stream_url = (
				getattr(self._player, "_current_url_resolved", None)
				or getattr(self._player, "_current_url", None)
			)
			if not stream_url:
				# Called from the main thread (no wx.CallAfter needed).
				# Translators: Same as the triple-press case, spoken by the fourth press (force recognition) when there's no stream URL to even attempt recognition on.
				_speak_on_demand(_("No track info available"))
			else:
				# Translators: Spoken when the fourth press starts forced Shazam recognition, regardless of whether ICY metadata exists.
				_speak_on_demand(_("Starting music recognition…"))
				self._start_music_recognition(stream_url)

	@script(
		# Equivalent to pressing Control+Windows+I (or F2 in the dialog) twice.
		# Opens the station details dialog for the currently playing station.
		# Provided as an unbound gesture so users who have difficulty with
		# rapid key presses can assign a single keystroke to this action.
		# Translators: Name of an NVDA command; unbound-gesture equivalent of pressing Ctrl+Win+I (or F2 in the dialog) twice.
		description=_("Show details of the currently playing station"),
		category=_("freeAudio"),
	)
	def script_showStationDetails(self, gesture):
		if not self._player.has_media():
			# Translators: Same "not active" message as What's Playing, spoken here when this standalone show-details gesture is used with nothing playing.
			ui.message(_("freeAudio is not active"))
			return
		if not getattr(self, "_whats_playing_dialog_open", False):
			self._whats_playing_dialog_open = True
			wx.CallAfter(self._show_station_details_dialog)

	@script(
		# Equivalent to pressing Control+Windows+I (or F2 in the dialog) three times.
		# Copies the current ICY track title to the clipboard, or starts Shazam
		# music recognition when no metadata is available.
		# Provided as an unbound gesture so users who have difficulty with
		# rapid key presses can assign a single keystroke to this action.
		# Translators: Name of an NVDA command; unbound-gesture equivalent of pressing Ctrl+Win+I (or F2 in the dialog) three times.
		description=_("Copy current track info to clipboard, or start music recognition if unavailable"),
		category=_("freeAudio"),
		speakOnDemand=True,
	)
	def script_copyTrackInfo(self, gesture):
		if not self._player.has_media():
			# Translators: Same "not active" message as elsewhere, spoken here when this standalone copy/recognize gesture is used with nothing playing.
			_speak_on_demand(_("freeAudio is not active"))
			return
		import time as _time
		token = _time.monotonic()
		self._whats_playing_token = token

		def _copy_or_recognize(tok=token):
			from . import radioPlayer as _rp
			icy = self._player.get_icy_title()
			if not icy:
				url = (
					getattr(self._player, "_current_url_resolved", None)
					or getattr(self._player, "_current_url", None)
				)
				if url:
					icy = _rp._read_icy_title_via_playlist(url)
			# Abort if a concurrent gesture (e.g. force-recognition) changed the token.
			if getattr(self, "_whats_playing_token", None) != tok:
				return
			if icy:
				wx.CallAfter(self._copy_to_clipboard, icy)
			else:
				stream_url = (
					getattr(self._player, "_current_url_resolved", None)
					or getattr(self._player, "_current_url", None)
				)
				if not stream_url:
					# Translators: Same as the What's Playing triple-press case, spoken here when this standalone gesture finds no ICY metadata and no stream URL either.
					wx.CallAfter(_speak_on_demand, _("No track info available"))
					return
				# Translators: Same as the What's Playing triple-press case, spoken before starting Shazam recognition.
				wx.CallAfter(_speak_on_demand, _("No track metadata found. Starting music recognition…"))
				self._start_music_recognition(stream_url)

		threading.Thread(target=_copy_or_recognize, daemon=True).start()

	@script(
		# Equivalent to pressing Control+Windows+I (or F2 in the dialog) four times.
		# Forces Shazam music recognition regardless of whether ICY metadata is present.
		# Provided as an unbound gesture so users who have difficulty with
		# rapid key presses can assign a single keystroke to this action.
		# Translators: Name of an NVDA command; unbound-gesture equivalent of pressing Ctrl+Win+I (or F2 in the dialog) four times.
		description=_("Force music recognition for the currently playing stream"),
		category=_("freeAudio"),
		speakOnDemand=True,
	)
	def script_forceMusicRecognition(self, gesture):
		if not self._player.has_media():
			# Translators: Same "not active" message as elsewhere, spoken here when this standalone force-recognition gesture is used with nothing playing.
			_speak_on_demand(_("freeAudio is not active"))
			return
		stream_url = (
			getattr(self._player, "_current_url_resolved", None)
			or getattr(self._player, "_current_url", None)
		)
		if not stream_url:
			# Translators: Same as elsewhere, spoken when this standalone gesture has no stream URL to attempt recognition on.
			_speak_on_demand(_("No track info available"))
		else:
			# Translators: Same as elsewhere, spoken when this standalone gesture starts forced Shazam recognition.
			_speak_on_demand(_("Starting music recognition…"))
			self._start_music_recognition(stream_url)

	def _whats_playing_from_dialog(self):
		"""Called from the station browser when F2 is pressed.

		Mirrors script_whatsPlaying exactly:
		  1× → announce what is playing
		  2× → open station details dialog (delayed so a 3rd press can cancel)
		  3× → copy ICY track to clipboard, or start Shazam if no metadata
		  4× → force Shazam recognition regardless of ICY metadata

		A manual time-based counter is used instead of getLastScriptRepeatCount()
		because F2 is a dialog-local key, not an NVDA script gesture.
		Presses within 600 ms of each other are counted as multi-press.
		"""
		import time as _time

		active_sched = self._recorder.get_active_scheduled()

		if not self._player.has_media():
			# Radio inactive — report any active scheduled recordings.
			if active_sched:
				# Translators: Same as the Ctrl+Win+I version, spoken here by the F2 dialog equivalent.
				parts = [_("Radio inactive. Active scheduled recordings:")]
				for sched_rec in active_sched:
					parts.append(sched_rec.station.get("name", "").strip())
				ui.message("  ".join(parts))
			else:
				# Translators: Same "not active" message as elsewhere, spoken here by the F2 dialog equivalent of What's Playing.
				ui.message(_("freeAudio is not active"))
			return

		name = self._current_name_with_jukebox_entry()

		# --- Multi-press counter (time-based) ---
		now   = _time.monotonic()
		last_t = getattr(self, "_f2_last_time", 0)
		count  = getattr(self, "_f2_count", 0)

		if now - last_t < 0.6:
			count += 1
		else:
			count = 0

		self._f2_last_time = now
		self._f2_count     = count

		# --- 1st press: announce what is playing ---
		if count == 0:
			if self._player.is_playing():
				# Generate a token so the background thread can detect a follow-up press.
				token = _time.monotonic()
				self._whats_playing_token = token

				def _announce(tok=token):
					from . import radioPlayer as _rp
					icy = self._player.get_icy_title()
					if not icy:
						url = (
							getattr(self._player, "_current_url_resolved", None)
							or getattr(self._player, "_current_url", None)
						)
						if url:
							icy = _rp._read_icy_title_via_playlist(url)
					# Abort if a later press has already changed the token.
					if getattr(self, "_whats_playing_token", None) != tok:
						return
					if icy:
						# Translators: Same What's Playing announcement as script_whatsPlaying, spoken here by the F2 in-dialog variant (_whats_playing_from_dialog); %(station)s/%(track)s as above.
						msg = _("Playing: %(station)s — %(track)s") % {
							"station": name, "track": icy
						}
					else:
						# Translators: Same fallback as script_whatsPlaying, used when no ICY track title is available.
						msg = _("Playing: %s") % name
					station = self._player.get_current_station()
					if _is_seekable_media(station):
						ok, pos, length = self._player.get_playback_position()
						if ok and length > 0:
							# Translators: Same elapsed/remaining wording as script_whatsPlaying, appended here for a podcast/audiobook.
							msg += ". " + _("%(elapsed)s elapsed, %(remaining)s remaining") % {
								"elapsed": _format_duration(pos),
								"remaining": _format_duration(max(0.0, length - pos)),
							}
					msg += self._position_suffix()
					if self._recorder.is_recording():
						# Translators: Same active-recording announcement as script_whatsPlaying.
						msg += ". " + _("Recording: %s") % self._recorder.get_station_name()
					for sched_rec in self._recorder.get_active_scheduled():
						# Translators: Same active-scheduled-recording announcement as script_whatsPlaying.
						msg += ". " + _("Scheduled recording: %s") % sched_rec.station.get("name", "").strip()
					wx.CallAfter(ui.message, msg)
				threading.Thread(target=_announce, daemon=True).start()
			else:
				# Translators: Same Paused announcement as script_whatsPlaying, spoken here by the F2 dialog equivalent.
				msg = _("Paused: %s") % name
				station = self._player.get_current_station()
				if _is_seekable_media(station):
					ok, pos, length = self._player.get_playback_position()
					if not ok or pos <= 0.0:
						url = station.get("url")
						pos = self._player.get_podcast_position(url)
						length = getattr(station, "duration_seconds", 0) or 0
						ok = pos > 0.0
					if ok and pos > 0.0:
						if length > 0:
							# Translators: Same elapsed/remaining wording as script_whatsPlaying's paused case.
							msg += ". " + _("%(elapsed)s elapsed, %(remaining)s remaining") % {
								"elapsed": _format_duration(pos),
								"remaining": _format_duration(max(0.0, length - pos)),
							}
						else:
							# Translators: Same elapsed-only wording as script_whatsPlaying's paused case.
							msg += ". " + _("%(elapsed)s elapsed") % {"elapsed": _format_duration(pos)}

				msg += self._position_suffix()
				if self._recorder.is_recording():
					# Translators: Same active-recording announcement as script_whatsPlaying's paused case.
					msg += ". " + _("Recording: %s") % self._recorder.get_station_name()
				for sched_rec in active_sched:
					# Translators: Same active-scheduled-recording announcement as script_whatsPlaying's paused case.
					msg += ". " + _("Scheduled recording: %s") % sched_rec.station.get("name", "").strip()
				ui.message(msg)

		# --- 2nd press: open station details dialog (delayed, cancelable) ---
		elif count == 1:
			self._whats_playing_token = None
			old_dlg_timer = getattr(self, "_whats_playing_dlg_timer", None)
			if old_dlg_timer:
				old_dlg_timer.Stop()
			def _open_details():
				self._whats_playing_dlg_timer = None
				if not getattr(self, "_whats_playing_dialog_open", False):
					self._whats_playing_dialog_open = True
					self._show_station_details_dialog()
			self._whats_playing_dlg_timer = wx.CallLater(350, _open_details)

		# --- 3rd press: copy ICY track to clipboard, or start Shazam if no metadata ---
		elif count == 2:
			token = _time.monotonic()
			self._whats_playing_token = token
			dlg_timer = getattr(self, "_whats_playing_dlg_timer", None)
			if dlg_timer:
				dlg_timer.Stop()
				self._whats_playing_dlg_timer = None

			def _copy_or_recognize(tok=token):
				from . import radioPlayer as _rp
				icy = self._player.get_icy_title()
				if not icy:
					url = (
						getattr(self._player, "_current_url_resolved", None)
						or getattr(self._player, "_current_url", None)
					)
					if url:
						icy = _rp._read_icy_title_via_playlist(url)
				# If a 4th press arrived the token has already changed — abort.
				if getattr(self, "_whats_playing_token", None) != tok:
					return
				if icy:
					wx.CallAfter(self._copy_to_clipboard, icy)
				else:
					stream_url = (
						getattr(self._player, "_current_url_resolved", None)
						or getattr(self._player, "_current_url", None)
					)
					if not stream_url:
						# Translators: Same as the Ctrl+Win+I triple-press case, spoken here by the F2 dialog equivalent (3rd press).
						wx.CallAfter(ui.message, _("No track info available"))
						return
					# Translators: Same as the Ctrl+Win+I triple-press case, spoken here by the F2 dialog equivalent before starting Shazam recognition.
					wx.CallAfter(ui.message, _("No track metadata found. Starting music recognition…"))
					self._start_music_recognition(stream_url)
			threading.Thread(target=_copy_or_recognize, daemon=True).start()

		# --- 4th press: force Shazam recognition regardless of ICY metadata ---
		elif count == 3:
			self._whats_playing_token = None
			dlg_timer = getattr(self, "_whats_playing_dlg_timer", None)
			if dlg_timer:
				dlg_timer.Stop()
				self._whats_playing_dlg_timer = None
			stream_url = (
				getattr(self._player, "_current_url_resolved", None)
				or getattr(self._player, "_current_url", None)
			)
			if not stream_url:
				# Translators: Same as the Ctrl+Win+I fourth-press case, spoken here by the F2 dialog equivalent (4th press).
				ui.message(_("No track info available"))
			else:
				# Translators: Same as the Ctrl+Win+I fourth-press case, spoken here by the F2 dialog equivalent.
				ui.message(_("Starting music recognition…"))
				self._start_music_recognition(stream_url)
			# Reset counter so a further press starts from 1× again.
			self._f2_count = 0

	def _stop_from_dialog(self):
		"""Called from the station window when F8 is pressed — same logic as script_stop."""
		has_instant   = self._recorder.is_recording()
		active_sched  = self._recorder.get_active_scheduled()
		has_scheduled = bool(active_sched)

		if has_instant or has_scheduled:
			parts = []
			if has_instant:
				# Translators: Line listing an in-progress instant recording in the F8 stop-confirmation dialog; %s is the station name.
				parts.append(_("Instant recording: %s") % self._recorder.get_station_name())
			for sched_rec in active_sched:
				# Translators: Line listing an active scheduled recording in the F8 stop-confirmation dialog; %s is the station name.
				parts.append(_("Scheduled recording: %s") % sched_rec.station.get("name", "").strip())
			rec_list = "\n".join(parts)
			# Translators: Body of the F8 stop-confirmation dialog; %s is the newline-joined list of recordings built just above.
			msg = _(
				"The following recordings are active and will be stopped:\n%s\n\nStop radio and end all recordings?"
			) % rec_list

			def _confirm():
				dlg = wx.MessageDialog(
					gui.mainFrame,
					msg,
					# Translators: Title of the F8 stop-confirmation dialog.
					_("Active Recordings"),
					wx.YES_NO | wx.NO_DEFAULT | wx.ICON_WARNING,
				)
				result = dlg.ShowModal()
				dlg.Destroy()
				if result == wx.ID_YES:
					cancelled = self._cancel_pending_play()
					if self._recorder.is_recording():
						self._recorder.stop(self._player)
					self._recorder.stop_active_scheduled()
					if self._player.has_media() or cancelled == "started":
						self._player.stop()
					self._stations      = []
					self._current_index = -1
					# Translators: Spoken by F8 (stop) after confirming the stop and ending any active recordings.
					_notify(_("freeAudio stopped"))

			wx.CallAfter(_confirm)
			return

		if not self._player.has_media():
			# A play request may still be waiting on its connectivity check.
			cancelled = self._cancel_pending_play()
			if cancelled:
				if cancelled == "started":
					self._player.stop()
				# Translators: Spoken by F8 (stop) when it cancels a station that was still starting.
				_notify(_("freeAudio stopped"))
				return
			# Translators: Same "not active" message as elsewhere, spoken here when F8 (stop) is pressed with nothing playing and no recordings active.
			ui.message(_("freeAudio is not active"))
			return

		self._cancel_pending_play()
		self._player.stop()
		self._stations      = []
		self._current_index = -1
		# Translators: Spoken by F8 (stop) when there were no active recordings to confirm about.
		_notify(_("freeAudio stopped"))

	def _announce_now(self):
		"""Announce the currently playing station name (and ICY track if available).
		Used as a hotkey action so the user can get station info without opening any dialog.
		Mirrors the single-press behaviour of script_whatsPlaying.
		"""
		if not self._player.has_media():
			# Translators: Same "not active" message as elsewhere, spoken here by this hotkey-triggered station announcement.
			ui.message(_("freeAudio is not active"))
			return
		name = self._current_name_with_jukebox_entry()
		if self._player.is_playing():
			def _read_and_announce():
				from . import radioPlayer as _rp
				icy = self._player.get_icy_title()
				if not icy:
					url = (
						getattr(self._player, "_current_url_resolved", None)
						or getattr(self._player, "_current_url", None)
					)
					if url:
						icy = _rp._read_icy_title_via_playlist(url)
				if icy:
					# Translators: Same Playing announcement as script_whatsPlaying, spoken here by this hotkey-triggered variant.
					msg = _("Playing: %(station)s — %(track)s") % {
						"station": name, "track": icy
					}
				else:
					# Translators: Same fallback as script_whatsPlaying, used when no ICY track title is available.
					msg = _("Playing: %s") % name
				station = self._player.get_current_station()
				if _is_seekable_media(station):
					ok, pos, length = self._player.get_playback_position()
					if ok and length > 0:
						# Translators: Same elapsed/remaining wording as elsewhere, appended here for a podcast/audiobook.
						msg += ". " + _("%(elapsed)s elapsed, %(remaining)s remaining") % {
							"elapsed": _format_duration(pos),
							"remaining": _format_duration(max(0.0, length - pos)),
						}
				msg += self._position_suffix()
				wx.CallAfter(ui.message, msg)
			threading.Thread(target=_read_and_announce, daemon=True).start()
		else:
			# Translators: Same Paused announcement as elsewhere, spoken here by this hotkey-triggered variant.
			_notify((_("Paused: %s") % name) + self._position_suffix())

	def _build_station_details(self):
		"""Return information about whatever is currently playing as a list
		of (label, value) rows, tailored to what kind of source it is:
		a plain radio station (radio-browser fields - country, bitrate,
		stream URL, ...), a podcast episode, an audiobook chapter (GETEM
		or LibriVox), or a local jukebox track. Podcasts, audiobooks and
		jukebox tracks carry none of the radio-browser fields (country/
		language/bitrate/codec/homepage/votes) and showing "Stream URL"
		for them is actively misleading - for a podcast it's just the one
		episode's file, for an audiobook (GETEM especially) it can be a
		temporary local streaming proxy address that won't mean anything
		to the user or work once copied elsewhere, and for a jukebox
		track it's simply the local file path (shown as "File" instead) -
		so each kind gets its own field set instead of reusing the
		radio-station rows with the inapplicable ones dropped."""
		s = self._player.get_current_station()
		if not s:
			return []

		media_kind = s.get("media_kind")

		if media_kind == "audiobook":
			return self._build_audiobook_details(s)
		if media_kind == "podcast":
			return self._build_podcast_details(s)
		if media_kind == "jukebox":
			return self._build_jukebox_details(s)
		return self._build_radio_station_details(s)

	def _build_radio_station_details(self, s):
		"""Details rows for a plain radio-browser station."""
		from .utils import country_name as _country_name

		rows = []

		name = s.get("name", "").strip()
		if name:
			# Translators: Field-name row header in this dialog's station-details table; value is the station name.
			rows.append((_("Station"), name))

		icy = self._player.get_icy_title()
		if icy:
			# Translators: Field-name row header for the current ICY track title, when the station broadcasts one.
			rows.append((_("Now playing"), icy))

		country_code = s.get("countrycode", "").strip()
		country      = s.get("country", "").strip()
		if country_code:
			display_country = _country_name(country_code)
			if country and country.lower() != display_country.lower():
				display_country = "%s (%s)" % (display_country, country)
			# Translators: Field-name row header for the country field; value is the resolved country name, optionally with the raw code in parentheses.
			rows.append((_("Country"), display_country))
		elif country:
			# Translators: Same field-name row header as above, used when only the raw country string (no resolvable code) is available.
			rows.append((_("Country"), country))

		language = _station_language_text(s)
		if language:
			# Translators: Field-name row header for the station's language field.
			rows.append((_("Language"), language))

		tags = s.get("tags", "").strip()
		if tags:
			first_tags = ", ".join(
				t.strip() for t in tags.split(",")[:5] if t.strip()
			)
			# Translators: Field-name row header for the station's tags/genre field; value is the first few comma-joined tags.
			rows.append((_("Genre"), first_tags))

		bitrate = s.get("bitrate", 0)
		try:
			bitrate = int(bitrate)
		except (TypeError, ValueError):
			bitrate = 0
		codec = s.get("codec", "").strip()
		if bitrate and codec:
			# Translators: Field-name row header shown when both codec and bitrate are known together, e.g. 'MP3, 128 kbps' as the value.
			rows.append((_("Format"), "%s, %d kbps" % (codec, bitrate)))
		elif bitrate:
			# Translators: Field-name row header shown when only the bitrate (no codec) is known.
			rows.append((_("Bitrate"), "%d kbps" % bitrate))
		elif codec:
			# Translators: Field-name row header shown when only the codec (no bitrate) is known.
			rows.append((_("Codec"), codec))

		homepage = s.get("homepage", "").strip()
		if homepage:
			# Translators: Field-name row header for the station's homepage URL.
			rows.append((_("Website"), homepage))

		stream_url = s.get("url_resolved", "").strip() or s.get("url", "").strip()
		if stream_url:
			# Translators: Field-name row header for the resolved audio stream URL.
			rows.append((_("Stream URL"), stream_url))

		votes = s.get("votes", 0)
		try:
			votes = int(votes)
		except (TypeError, ValueError):
			votes = 0
		if votes:
			# Translators: Field-name row header for the station's Radio Browser vote count.
			rows.append((_("Votes"), str(votes)))

		return rows

	def _build_podcast_details(self, s):
		"""Details rows for a podcast episode. Replaces the radio-station
		fields with ones that actually apply: the podcast (feed) it's
		from, plus an "Episode details" block that reuses the exact same
		By/Published/Duration/description text and strings the Podcasts
		tab's episode-details box shows (via
		RadioDialog._format_episode_details()) - see
		radioDialog._format_podcast_episode_lines() - rather than
		re-inventing separate, newly-translated fields for the same
		information. Also shows the episode's own audio URL (labelled as
		such rather than the generic "Stream URL", since there's only
		ever the one URL here, not a resolved-vs-fallback pair the way a
		radio station can have)."""
		from .radioDialog import _format_podcast_episode_lines

		rows = []

		name = s.get("name", "").strip()
		if name:
			# Translators: Field-name row header in this dialog's podcast-episode details table; value is the episode title.
			rows.append((_("Episode"), name))

		feed_url = s.get("podcast_feed_url", "").strip()
		if feed_url:
			# Translators: Field-name row header for the parent podcast feed's URL.
			rows.append((_("Podcast"), feed_url))

		published = s.get("episode_published", "").strip()
		lines = _format_podcast_episode_lines(
			author=s.get("podcast_author", "").strip(),
			published=self._format_episode_date(published) if published else "",
			duration=s.get("episode_duration", "").strip(),
			description=s.get("description", "").strip(),
		)
		if lines:
			# Translators: Field-name row header for the multi-line block of episode metadata (author, published date, duration, description) built by radioDialog.py's _format_podcast_episode_lines().
			rows.append((_("Episode details"), "\n".join(lines)))

		episode_url = s.get("url_resolved", "").strip() or s.get("url", "").strip()
		if episode_url:
			# Translators: Field-name row header for the resolved episode audio URL.
			rows.append((_("Episode URL"), episode_url))

		return rows

	def _build_jukebox_details(self, s):
		"""Details rows for a local jukebox track: the file path plus its
		technical properties (size/duration/bitrate/sample rate/channels/
		bit depth/format), all pre-computed by jukebox._get_track_audio_info()
		and carried on the station dict under "jukebox_*" keys - see
		jukebox.JukeboxTrack.to_dict(). Any field the probe for this
		file's format couldn't determine is simply left out of the list
		rather than shown as "Unknown", same as every other details block
		here does for blank/missing fields."""
		rows = []

		name = s.get("name", "").strip()
		if name:
			# Translators: Field-name row header for a local jukebox file; value is the track title/filename.
			rows.append((_("Track"), name))

		path = s.get("url", "").strip()
		if path:
			# Translators: Field-name row header for the track's full file path.
			rows.append((_("File"), path))

		size_bytes = s.get("jukebox_size_bytes")
		if size_bytes:
			# Translators: Field-name row header for the track's file size.
			rows.append((_("Size"), _format_file_size(size_bytes)))

		duration = s.get("jukebox_duration_seconds")
		if duration:
			# Translators: Field-name row header for the track's duration.
			rows.append((_("Duration"), _format_duration(duration)))

		fmt = s.get("jukebox_format", "").strip()
		if fmt:
			# Translators: Field-name row header for the track's audio file format/container.
			rows.append((_("Format"), fmt))

		bitrate = s.get("jukebox_bitrate_kbps")
		if bitrate:
			# Translators: Field-name row header for the track's audio bitrate; value has its own %d-based unit string.
			rows.append((_("Bitrate"), _("%d kbps") % bitrate))

		sample_rate = s.get("jukebox_sample_rate")
		if sample_rate:
			# Translators: Field-name row header for the track's sample rate; value has its own %.1f-based unit string.
			rows.append((_("Sample rate"), locale.format_string(_("%.1f kHz"), sample_rate / 1000.0)))

		channels = s.get("jukebox_channels")
		if channels:
			# Translators: shown as a jukebox track's channel count in the details dialog
			channel_names = {1: _("Mono"), 2: _("Stereo")}
			# Translators: Field-name row header for the track's channel count (mono/stereo/etc.).
			rows.append((_("Channels"), channel_names.get(channels, str(channels))))

		bit_depth = s.get("jukebox_bit_depth")
		if bit_depth:
			# Translators: Field-name row header for the track's bit depth; value has its own %d-based unit string.
			rows.append((_("Bit depth"), _("%d-bit") % bit_depth))

		return rows

	def _build_audiobook_details(self, s):
		"""Details rows for a GETEM/LibriVox audiobook chapter. Shows
		which chapter this is, then an "Audio book details" block that
		reuses the exact same Source/Author/Narrator/Publisher/Type/
		description text and strings the Audio Books tab's details box
		shows (via RadioDialog._format_getem_details()) - see
		radioDialog._format_audiobook_lines() - rather than re-inventing
		separate, newly-translated fields for the same information.
		Crucially, the "link" shown here is the book's own detail page
		(getem_detail_url) rather than the chapter's audio URL: for GETEM
		that URL is a temporary local streaming-proxy address (see
		getem.get_stream_url()) that's meaningless once copied out of the
		dialog, and even for LibriVox (a plain public archive.org file
		link) it points at one chapter, not the book the user actually
		thinks of themselves as listening to."""
		from .radioDialog import _format_audiobook_lines

		rows = []

		name = s.get("name", "").strip()
		if name:
			# Translators: Field-name row header in this dialog's audio-book details table; value is the book title.
			rows.append((_("Book"), name))

		chapter_title = s.get("audiobook_chapter_title", "").strip()
		chapter_index = s.get("getem_chapter_index")
		chapter_count = s.get("audiobook_chapter_count") or 0
		if chapter_title:
			if isinstance(chapter_index, int) and chapter_count:
				rows.append((
					# Translators: Field-name row header for the current chapter/part when both its position and the total count are known; value is "Title (n/total)".
					_("Chapter"),
					"%s (%d/%d)" % (chapter_title, chapter_index + 1, chapter_count),
				))
			else:
				# Translators: Same field-name row header as above, used when the chapter position/total count is not known - just the chapter title.
				rows.append((_("Chapter"), chapter_title))

		lines = _format_audiobook_lines(
			source_label=s.get("audiobook_source", "").strip(),
			author=s.get("author", "").strip(),
			narrator=s.get("narrator", "").strip(),
			publisher=s.get("publisher", "").strip(),
			format_label=s.get("audiobook_format", "").strip(),
			chapter_count=chapter_count,
			description=s.get("description", "").strip(),
			# Only set for GETEM "Sesli Betimleme" works - see
			# getem.GetemBook.to_dict() - so this is "" for anything
			# else, same as author/narrator/etc. above when GETEM had
			# nothing for those either.
			original_title=s.get("audiobook_original_title", "").strip(),
			director=s.get("audiobook_director", "").strip(),
			release_year=s.get("audiobook_release_year", "").strip(),
			imdb_rating=s.get("audiobook_imdb_rating", "").strip(),
			actors=s.get("audiobook_actors", "").strip(),
		)
		if lines:
			# Translators: Field-name row header for the multi-line block of audio-book metadata (author, narrator, publisher, etc.) built by radioDialog.py's _format_audiobook_lines().
			rows.append((_("Audio book details"), "\n".join(lines)))

		book_url = s.get("getem_detail_url", "").strip()
		if book_url:
			# Translators: Field-name row header for the book's GETEM detail-page URL.
			rows.append((_("Book link"), book_url))

		return rows

	@staticmethod
	def _format_episode_date(iso_string):
		"""Best-effort human-readable rendering of a
		PodcastEpisode.to_dict() "episode_published" ISO timestamp,
		matching the plain str(datetime) formatting
		RadioDialog._format_episode_details() already uses for the same
		value (via PodcastEpisode.published, a datetime there rather than
		the isoformat() string station_dict carries) so both dialogs show
		the date the same way. Falls back to the raw string if it can't
		be parsed, since showing something is better than dropping the
		row."""
		import datetime
		try:
			return str(datetime.datetime.fromisoformat(iso_string))
		except ValueError:
			return iso_string

	def _show_station_details_dialog(self):
		"""Show station details in an accessible dialog window."""
		rows = self._build_station_details()
		if not rows:
			# Translators: Spoken if none of the station/track/podcast/audiobook detail fields have any data to show.
			ui.message(_("No station detail available"))
			return

		dlg = wx.Dialog(
			gui.mainFrame,
			# Translators: Title of this track-info details dialog.
			title=_("Station Details"),
			style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER,
		)
		sizer = wx.BoxSizer(wx.VERTICAL)

		# One label + read-only text box per field.
		# NVDA reads this as "Label: value, read-only edit"; Tab navigates between fields.
		grid = wx.FlexGridSizer(cols=2, vgap=6, hgap=8)
		grid.AddGrowableCol(1, 1)

		field_ctrls = {}  # field_name -> TextCtrl (for later updates)
		first_ctrl = None
		for field, value in rows:
			label = wx.StaticText(dlg, label=field + ":")
			ctrl  = wx.TextCtrl(
				dlg,
				value=value,
				style=wx.TE_READONLY | wx.TE_MULTILINE | wx.BORDER_SIMPLE,
			)
			ctrl.SetName(field)
			line_height = ctrl.GetCharHeight()
			line_count  = max(1, value.count("\n") + 1)
			ctrl.SetMinSize((-1, line_height * line_count + 8))
			grid.Add(label, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
			grid.Add(ctrl,  1, wx.EXPAND)
			field_ctrls[field] = ctrl
			if first_ctrl is None:
				first_ctrl = ctrl

		sizer.Add(grid, 1, wx.EXPAND | wx.ALL, 10)

		# "Copy all" button — copies all details to clipboard in one action
		# Translators: Button label; copies every detail row shown in this dialog to the clipboard as text.
		copy_btn = wx.Button(dlg, label=_("&Copy all to clipboard"))
		def _on_copy(evt):
			text = "\n".join("%s: %s" % (f, v) for f, v in rows)
			if wx.TheClipboard.Open():
				wx.TheClipboard.SetData(wx.TextDataObject(text))
				wx.TheClipboard.Close()
				# Translators: Spoken after the Copy All button succeeds.
				ui.message(_("Station details copied to clipboard"))
		copy_btn.Bind(wx.EVT_BUTTON, _on_copy)

		btn_row = wx.BoxSizer(wx.HORIZONTAL)
		btn_row.Add(copy_btn, 0, wx.RIGHT, 8)
		btn_row.Add(dlg.CreateButtonSizer(wx.OK), 0)
		sizer.Add(btn_row, 0, wx.ALIGN_RIGHT | wx.ALL, 8)

		dlg.SetSizer(sizer)
		dlg.SetSize((580, min(120 + len(rows) * 38, 520)))
		dlg.CenterOnParent()

		if first_ctrl:
			wx.CallAfter(first_ctrl.SetFocus)

		# If track info is not yet available, fetch it in the background and
		# insert into dialog. Only applies to plain radio stations - ICY
		# metadata (and the "Station"/"Now playing" rows this inserts
		# next to) doesn't exist for podcasts or audiobooks, and probing
		# for it there would just be a wasted background fetch against a
		# podcast episode URL or a temporary GETEM streaming-proxy address.
		current_station = self._player.get_current_station() or {}
		# Translators: Same "Now playing" field-name row header as _build_radio_station_details, referenced here to check whether that row already exists in the dialog.
		now_playing_label = _("Now playing")
		if not _is_seekable_media(current_station) and now_playing_label not in field_ctrls:
			def _fetch_icy_and_update():
				from . import radioPlayer as _rp
				icy = self._player.get_icy_title()
				if not icy:
					url = (
						getattr(self._player, "_current_url_resolved", None)
						or getattr(self._player, "_current_url", None)
					)
					if url:
						icy = _rp._read_icy_title_via_playlist(url)
				if not icy:
					return

				def _insert_icy():
					if not dlg or not dlg.IsShown():
						return
					# Translators: Same "Station" field-name row header as _build_radio_station_details, referenced here to find that row's position so the "Now playing" row can be inserted right after it.
					station_label = _("Station")
					insert_pos = 0
					for i, (f, v) in enumerate(rows):
						if f == station_label:
							insert_pos = i + 1
							break
					rows.insert(insert_pos, (now_playing_label, icy))
					# Insert only the new row. Rebuilding the whole grid would
					# destroy the field that has focus, and Windows would then
					# move focus to the "Copy all" button.
					lbl = wx.StaticText(dlg, label=now_playing_label + ":")
					ctrl = wx.TextCtrl(
						dlg,
						value=icy,
						style=wx.TE_READONLY | wx.TE_MULTILINE | wx.BORDER_SIMPLE,
					)
					ctrl.SetName(now_playing_label)
					line_height = ctrl.GetCharHeight()
					line_count  = max(1, icy.count("\n") + 1)
					ctrl.SetMinSize((-1, line_height * line_count + 8))
					# Two grid cells per row: label, then field.
					grid.Insert(insert_pos * 2, lbl, 0, wx.ALIGN_CENTER_VERTICAL | wx.ALIGN_RIGHT)
					grid.Insert(insert_pos * 2 + 1, ctrl, 1, wx.EXPAND)
					field_ctrls[now_playing_label] = ctrl
					dlg.SetSize((580, min(120 + len(rows) * 38, 520)))
					dlg.Layout()

				wx.CallAfter(_insert_icy)

			threading.Thread(target=_fetch_icy_and_update, daemon=True).start()

		gui.mainFrame.prePopup()
		dlg.ShowModal()
		dlg.Destroy()
		gui.mainFrame.postPopup()
		self._whats_playing_dialog_open = False

	def _announce_station_details(self):
		"""Voice announcement — repeat==1 now opens a dialog; kept for internal use."""
		rows = self._build_station_details()
		if rows:
			ui.message("  ".join("%s: %s" % (k, v) for k, v in rows))
		else:
			# Translators: Same "no detail available" message as _show_station_details_dialog, spoken here by this older voice-only variant.
			ui.message(_("No station detail available"))

	def _copy_to_clipboard(self, text):
		if wx.TheClipboard.Open():
			wx.TheClipboard.SetData(wx.TextDataObject(text))
			wx.TheClipboard.Close()
			# Translators: Spoken after the triple-press/F2/gesture actions copy the current ICY track title to the clipboard; %s is the copied text.
			ui.message(_("Copied: %s") % text)
		else:
			# Translators: Spoken if the system clipboard can't be opened for the copy.
			ui.message(_("Could not access clipboard"))
		# Save to likedSongs.txt if the option is enabled
		if config.conf["freeAudio"].get("save_liked_songs", False):
			try:
				custom_dir = config.conf["freeAudio"].get("recordings_dir", "").strip()
				if custom_dir and os.path.isabs(custom_dir):
					recordings_dir = custom_dir
				else:
					recordings_dir = os.path.join(os.path.expanduser("~"), "Documents", "freeAudio Recordings")
				os.makedirs(recordings_dir, exist_ok=True)
				liked_path = os.path.join(recordings_dir, "likedSongs.txt")
				# Duplicate check: don't add the same song if it is already in the list
				existing = []
				if os.path.isfile(liked_path):
					with open(liked_path, encoding="utf-8") as fh:
						existing = [l.rstrip("\n") for l in fh if l.strip()]
				if text in existing:
					# Translators: Spoken instead of saving a duplicate when the copied track is already in likedSongs.txt; %s is the track text.
					ui.message(_("Already in liked songs: %s") % text)
				else:
					with open(liked_path, "a", encoding="utf-8") as fh:
						fh.write("%s\n" % text)
			except Exception as e:
				log.error("freeAudio: could not save liked song: %s", e)

	# Serialises the two ways a song-capture ends on its own: the recorder
	# spotting the track change inside its own stream (see
	# _on_recorder_song_boundary - exact, no polling delay) and the poll loop
	# below spotting it through BASS's copy of the title (fallback for streams
	# without in-band metadata, e.g. HLS). Whichever comes first wins; the
	# second finds nothing left to stop.
	_song_stop_lock = threading.Lock()

	def _finish_song_capture(self):
		with self._song_stop_lock:
			if not self._recorder.is_song_capture():
				return
			path = self._recorder.stop_song_capture()
		if path:
			# Translators: Same message as above, spoken here when song-capture auto-stops because the ICY track title changed (the song ended).
			wx.CallAfter(
				ui.message,
				_("Song recording saved: %s") % os.path.basename(path),
			)
		else:
			# Translators: Fallback spoken when auto-stop finds nothing to save (e.g. capture just started).
			wx.CallAfter(_notify, _("Song recording stopped"))

	def _on_recorder_song_boundary(self, title):
		"""Recorder callback: the recorded stream itself announced a new track.
		Runs on the recorder's writer thread, and finishing the capture joins
		that very thread - so hand it to a fresh one."""
		threading.Thread(
			target=self._finish_song_capture,
			daemon=True,
			name="freeAudio-SongBoundary",
		).start()

	def _icy_poll_loop(self):
		"""Background thread: polls ICY metadata every ~5 s and announces changes.

		When a song-capture recording is active the loop also watches for track
		changes.  As soon as the ICY title differs from the one that was current
		when recording started, the recording is stopped automatically and the
		user is notified via NVDA speech.
		"""
		import time as _time
		_INTERVAL = 5.0
		while not self._icy_poll_stop.wait(timeout=_INTERVAL):
			try:
				if not self._player.is_playing():
					# Player stopped/paused — clear memory so stale title is never re-announced.
					self._icy_last_title = None
					# If a song-capture was running while the station stopped, end it cleanly.
					# (A continuous capture is deliberately left running: like an
					# instant recording it has its own connection and outlives playback.)
					if self._recorder.is_song_capture() and not self._recorder.is_continuous_capture():
						path = self._recorder.stop_song_capture()
						if path:
							# Translators: Spoken when a song-capture recording is auto-finalized because the station itself stopped/paused; %s is the saved filename.
							wx.CallAfter(
								ui.message,
								_("Song recording saved: %s") % os.path.basename(path),
							)
					continue

				# Fetch the current ICY title (in-memory cache first, live probe as fallback).
				icy = self._player.get_icy_title()
				if not icy:
					from . import radioPlayer as _rp
					url = (
						getattr(self._player, "_current_url_resolved", None)
						or getattr(self._player, "_current_url", None)
					)
					if url:
						icy = _rp._read_icy_title_via_playlist(url)

				# ---------------------------------------------------------- #
				# Song-capture auto-stop: end recording when the track changes #
				# ---------------------------------------------------------- #
				if self._recorder.is_song_capture() and not self._recorder.is_continuous_capture():
					recorded_title = self._recorder.get_song_title()
					if icy and recorded_title and icy != recorded_title:
						# The track has changed — stop the recording automatically.
						self._finish_song_capture()

				if not icy:
					# This station publishes no ICY metadata.
					# Wipe last title so we never repeat the previous station's track
					# if/when we return to a metadata-capable station later.
					self._icy_last_title = ""
					continue

				# ---------------------------------------------------------- #
				# Track-change announcements (controlled by user setting)      #
				# ---------------------------------------------------------- #
				if not config.conf["freeAudio"].get("announce_track_changes", False):
					# Still keep _icy_last_title current for song-capture comparisons.
					if self._icy_last_title is None:
						self._icy_last_title = icy
					elif icy != self._icy_last_title:
						self._icy_last_title = icy
					continue

				if self._icy_last_title is None:
					# First read after a station change — announce immediately and store.
					self._icy_last_title = icy
					if config.conf["freeAudio"].get("track_change_voice", "nvda") == "sapi5":
						_sapi5_speak(icy)
					else:
						wx.CallAfter(_notify, icy)
					continue

				if icy != self._icy_last_title:
					self._icy_last_title = icy
					if config.conf["freeAudio"].get("track_change_voice", "nvda") == "sapi5":
						_sapi5_speak(icy)
					else:
						wx.CallAfter(_notify, icy)
			except Exception:
				pass

