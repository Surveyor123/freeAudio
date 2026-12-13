# -*- coding: utf-8 -*-
"""Command layer mode for freeAudio.

A sticky "layer" in which plain, unmodified keys control freeAudio, much like
a Winamp-style keyboard. The layer has NO default gesture: assign one to
"Toggle the freeAudio command layer" in NVDA's Input Gestures dialog.

How it works
------------
While the layer is active, GlobalPlugin.getScript() (overridden here) looks
the pressed key up in _LAYER_COMMANDS instead of NVDA's normal gesture map.
Nothing is bound/unbound dynamically, so there is nothing to clean up if
something goes wrong - leaving the layer is just flipping a flag.

* Bound keys run their command. Most keep the layer open (Z, X, C, V...).
* Commands that open a new window (dialog, folder, picker) close the layer
  first, so the new window receives keystrokes normally. Esc also closes it.
* Modifier-only key presses, NVDA key combos and any unbound combo that
  contains Alt or Windows pass straight through. That keeps NVDA itself,
  Alt+Tab, Win+D and the regular Ctrl+Windows+<key> commands usable.
* Any other unbound key is swallowed with a short low beep, so a stray
  keystroke can't type into whatever application has focus.
* While NVDA's input help is on, the layer is bypassed so keys can be
  explored normally.

Integration (see the two lines to add in __init__.py):
	from .commandLayerMixin import CommandLayerMixin
	class GlobalPlugin(CommandLayerMixin, BookmarkMixin, ...):
CommandLayerMixin must come first in the bases so its getScript() wins.
No __init__ changes are needed: all state lives in class-level defaults.
"""

import functools
import logging
import os
import time

import addonHandler
import config
import gui
import inputCore
import keyboardHandler
import tones
import scriptHandler
import ui
import wx
from scriptHandler import script

addonHandler.initTranslation()

log = logging.getLogger(__name__)


def _notify(msg):
	"""Announce msg honouring the add-on's 'mute notifications' setting."""
	try:
		from . import _notify as _addon_notify
		_addon_notify(msg)
	except Exception:
		ui.message(msg)


# ---------------------------------------------------------------------------
# Key table
# ---------------------------------------------------------------------------
# (gesture, handler, closes_layer)
#
# handler is either the name of a GlobalPlugin script ("script_xxx", exactly
# the scripts bound to Ctrl+Windows+<key> in __init__.py) or the name of a
# method of this mixin ("_cl_xxx"). "_cl_xxx:arg" passes arg as 2nd argument.
#
# closes_layer=True means the command opens a new window / picker, so the
# layer is closed BEFORE the command runs. _DOUBLE: see below.

# closes_layer value: the first press keeps the layer open, but pressing the
# same key a second time in a row (which these commands use for an extended
# action, possibly opening a window) closes it before the action runs.
_DOUBLE = "double"


def _build_commands():
	cmds = [
		# --- Keys that do what they do while the freeAudio window is open ---
		("kb:f1", "_cl_help", True),
		("kb:f2", "_cl_whats_playing", _DOUBLE),
		("kb:f3", "script_navPrevItem", False),
		("kb:f4", "script_navNextItem", False),
		("kb:shift+f3", "script_navPrevGroup", False),
		("kb:shift+f4", "script_navNextGroup", False),
		("kb:f5", "script_volumeDown", False),
		("kb:f6", "script_volumeUp", False),
		("kb:f7", "_cl_pause_resume", False),
		("kb:f8", "_cl_stop", False),
		# Renaming happens inside the Favourites tab, so F9 opens it.
		("kb:f9", "script_openFavoriteStations", True),
		("kb:f11", "_cl_output_device", True),
		("kb:f12", "_cl_add_bookmark", False),
		("kb:control+e", "_cl_toggle_equalizer", False),
		("kb:control+p", "_cl_equalizer_preset", True),

		# --- Same as Ctrl+Windows+<key> ---
		("kb:w", "script_openRecordingsFolder", True),
		("kb:e", "script_toggleRecord", False),
		("kb:r", "script_openDialog", True),
		("kb:t", "script_toggleTimeshift", False),
		("kb:u", "script_openJukebox", True),
		("kb:i", "script_whatsPlaying", _DOUBLE),
		("kb:o", "script_openPodcasts", True),
		("kb:p", "script_pauseResume", _DOUBLE),
		("kb:f", "script_openFavoriteStations", True),
		("kb:g", "script_goToTime", True),
		("kb:j", "script_timeshiftRewind", False),
		("kb:k", "script_timeshiftForward", False),
		("kb:alt+j", "script_timeshiftRewindFine", False),
		("kb:alt+k", "script_timeshiftForwardFine", False),
		("kb:shift+j", "script_playbackRateDown", False),
		("kb:shift+k", "script_playbackRateUp", False),
		("kb:control+j", "script_transposeDown", False),
		("kb:control+k", "script_transposeUp", False),
		("kb:control+pageUp", "script_previousFavoriteCategory", False),
		("kb:control+pageDown", "script_nextFavoriteCategory", False),

		# --- Winamp-style transport ---
		("kb:z", "script_navPrevItem", False),
		("kb:numpad4", "script_navPrevItem", False),
		("kb:x", "_cl_play", False),
		("kb:c", "script_pauseResume", False),
		("kb:space", "script_pauseResume", False),
		("kb:v", "script_stop", False),
		("kb:shift+v", "_cl_fade_stop", False),
		("kb:b", "script_navNextItem", False),
		("kb:numpad6", "script_navNextItem", False),
		("kb:numpad1", "_cl_jump:-10", False),
		("kb:numpad3", "_cl_jump:10", False),
		("kb:leftArrow", "script_timeshiftRewind", False),
		("kb:rightArrow", "script_timeshiftForward", False),
		("kb:alt+leftArrow", "script_timeshiftRewindFine", False),
		("kb:alt+rightArrow", "script_timeshiftForwardFine", False),
		("kb:shift+leftArrow", "script_transposeDown", False),
		("kb:shift+rightArrow", "script_transposeUp", False),
		("kb:pageUp", "script_playbackRateUp", False),
		("kb:pageDown", "script_playbackRateDown", False),
		("kb:upArrow", "script_volumeUp", False),
		("kb:downArrow", "script_volumeDown", False),

		# --- Extras for keys that were still free ---
		("kb:m", "_cl_toggle_mute", False),
		("kb:n", "_cl_toggle_notifications", False),
		("kb:l", "script_openLibrary", True),
		("kb:a", "script_addToFavorites", False),
		("kb:control+m", "script_mirrorAudio", True),
		("kb:shift+m", "script_toggleObligato", True),

		# --- Leaving the layer ---
		("kb:escape", "_cl_escape", False),
	]
	# 1..9, 0: type an item number; after a short pause that item is played.
	for digit in "1234567890":
		cmds.append(("kb:" + digit, "_cl_digit:" + digit, False))
	# Ctrl+1..Ctrl+9, Ctrl+0: toggle the audio effects, exactly like the
	# window does (the window skips its inserted "Weird" item for 8..0).
	for digit in "1234567890":
		if digit == "0":
			idx = 10
		else:
			i = int(digit) - 1
			idx = i + (1 if i >= 7 else 0)
		cmds.append(("kb:control+" + digit, "_cl_toggle_fx:%d" % idx, False))
	return cmds


_LAYER_COMMANDS = _build_commands()
_table_cache = None


def _command_table():
	"""Normalised gesture identifier -> (handler, closes_layer)."""
	global _table_cache
	if _table_cache is None:
		table = {}
		for gesture, handler, closes in _LAYER_COMMANDS:
			try:
				table[inputCore.normalizeGestureIdentifier(gesture)] = (handler, closes)
			except Exception:
				log.warning("freeAudio: bad layer gesture %r", gesture, exc_info=True)
		_table_cache = table
	return _table_cache


# Modifiers that make an *unbound* combination pass through untouched.
_PASSTHROUGH_MODIFIERS = frozenset((
	"alt", "leftalt", "rightalt",
	"windows", "leftwindows", "rightwindows",
	"nvda",
))

# How long after a double-press key the layer stays closed but still treats
# further presses of that same key as part of the multi-press (triple etc.).
_MULTI_PRESS_WINDOW = 0.7

# Pause after the last typed digit before the typed item number is played.
_NUMBER_ENTRY_DELAY_MS = 1200
_NUMBER_MAX_DIGITS = 5

_FADE_STEPS = 12
_FADE_INTERVAL_MS = 150


class CommandLayerMixin:
	"""Adds the toggleable, key-less 'command layer' to GlobalPlugin."""

	# Class-level defaults: no __init__ hook is needed.
	_cl_active = False
	_cl_fading = False
	_cl_premute_volume = None
	_cl_pending_ident = None
	_cl_preset_busy = False
	_cl_number_buffer = ""
	_cl_number_timer = None
	_cl_preset_windows = ()
	_cl_tail_ident = None
	_cl_tail_until = 0.0

	# ------------------------------------------------------------------
	# Layer on / off
	# ------------------------------------------------------------------

	@script(
		# Translators: Name of an NVDA command; turns the freeAudio command layer on or off. In the layer, single keys such as Z, X, C, V and B control playback.
		description=_("Toggle the freeAudio command layer"),
		# Translators: Name of the NVDA Input Gestures category that groups all freeAudio commands; normally the add-on name.
		category=_("freeAudio"),
	)
	def script_commandLayer(self, gesture):
		if self._cl_active:
			self._cl_exit(announce=True)
		else:
			self._cl_enter()

	def _cl_enter(self):
		self._cl_active = True
		tones.beep(880, 40)
		# Translators: Spoken when the freeAudio command layer is turned on.
		ui.message(_("Command layer on"))

	def _cl_exit(self, announce=False):
		if not self._cl_active:
			return
		self._cl_active = False
		self._cl_cancel_number()
		tones.beep(440, 40)
		if announce:
			# Translators: Spoken when the freeAudio command layer is turned off.
			ui.message(_("Command layer off"))

	def _cl_escape(self, gesture=None):
		self._cl_exit(announce=True)

	def _cl_unbound(self, gesture=None):
		"""Swallow a key the layer doesn't use."""
		tones.beep(150, 50)

	# ------------------------------------------------------------------
	# Gesture dispatch
	# ------------------------------------------------------------------

	def getScript(self, gesture):
		parent = super().getScript
		if not self._cl_active:
			return self._cl_tail_script(gesture) or parent(gesture)
		if inputCore.manager.isInputHelpActive:
			return parent(gesture)
		# Pressing only Ctrl/Shift/etc. must neither run nor close anything.
		if getattr(gesture, "isModifier", False):
			return parent(gesture)
		if not isinstance(gesture, keyboardHandler.KeyboardInputGesture):
			return parent(gesture)

		# The gesture the user assigned to the layer toggle always works,
		# even if it is a plain key that would otherwise be swallowed.
		base = parent(gesture)
		if base is not None and getattr(base, "__name__", "") == "script_commandLayer":
			return base

		try:
			identifiers = gesture.normalizedIdentifiers
		except Exception:
			return base
		table = _command_table()
		for identifier in identifiers:
			entry = table.get(identifier)
			if entry is not None:
				self._cl_pending_ident = identifier
				return self._cl_make_script(*entry)

		if self._cl_is_passthrough(identifiers):
			return base
		return self._cl_unbound

	def _cl_tail_script(self, gesture):
		"""Keep a double-press key's multi-press going after the layer closed.

		The layer closes on the 2nd press, but a 3rd (or later) press of the
		same key within the multi-press window must still reach the same
		script, with the same function object, so NVDA keeps counting.
		"""
		ident = self._cl_tail_ident
		if not ident or time.monotonic() > self._cl_tail_until:
			return None
		if not isinstance(gesture, keyboardHandler.KeyboardInputGesture):
			return None
		try:
			if ident not in gesture.normalizedIdentifiers:
				return None
		except Exception:
			return None
		entry = _command_table().get(ident)
		if entry is None or entry[1] != _DOUBLE:
			return None
		self._cl_pending_ident = ident
		return self._cl_make_script(*entry)

	@staticmethod
	def _cl_is_passthrough(identifiers):
		for identifier in identifiers:
			if not identifier.startswith("kb:"):
				continue
			parts = identifier[3:].split("+")
			if _PASSTHROUGH_MODIFIERS.intersection(p.lower() for p in parts[:-1]):
				return True
		return False

	def _cl_make_script(self, handler, closes_layer):
		name, _sep, arg = handler.partition(":")
		method = getattr(self, name, None)
		if method is None:
			log.warning("freeAudio: layer command %s is not available", name)
			return self._cl_unbound
		if closes_layer == _DOUBLE:
			return self._cl_double_press_script(handler, method)
		if not arg and not closes_layer:
			# Return the real bound method so NVDA's repeat counting
			# (double/triple press on Pause etc.) keeps working.
			return method

		def _run(gesture):
			if closes_layer:
				self._cl_exit()
			if arg:
				method(gesture, arg)
			else:
				method(gesture)

		try:
			functools.update_wrapper(_run, method)
		except Exception:
			pass
		return _run

	def _cl_double_press_script(self, handler, method):
		"""Script that closes the layer on the 2nd consecutive press.

		The wrapper is cached so NVDA sees the very same function on every
		press; a fresh function each time would reset its repeat counting.
		"""
		cache = self.__dict__.setdefault("_cl_double_cache", {})
		wrapper = cache.get(handler)
		if wrapper is None:
			def wrapper(gesture):
				if scriptHandler.getLastScriptRepeatCount() >= 1:
					self._cl_exit()
					self._cl_tail_ident = self._cl_pending_ident
					self._cl_tail_until = time.monotonic() + _MULTI_PRESS_WINDOW
				method(gesture)
			try:
				functools.update_wrapper(wrapper, method)
			except Exception:
				pass
			cache[handler] = wrapper
		return wrapper

	# ------------------------------------------------------------------
	# Access to the (possibly hidden) station browser dialog
	# ------------------------------------------------------------------

	def _cl_dialog(self):
		"""Return a usable RadioDialog, building a hidden one if needed.

		Several window shortcuts (effects, equalizer, podcast/audio book/
		jukebox lists) live on the dialog's widgets. The dialog is never
		destroyed on close, only hidden, so it can serve them while hidden;
		if it was never built it is created here WITHOUT being shown (the
		constructor does not show it, and prePopup() is only needed per
		Show(), see GlobalPlugin._open_dialog()).
		"""
		dialog = getattr(self, "_dialog", None)
		if dialog is not None:
			try:
				if bool(dialog) and dialog._notebook.GetPageCount() > 0:
					return dialog
			except Exception:
				pass
			try:
				dialog.Bind(wx.EVT_CLOSE, None)
				dialog.Destroy()
			except Exception:
				pass
			try:
				gui.mainFrame.postPopup()
			except Exception:
				pass
			self._dialog = None
		try:
			from .radioDialog import RadioDialog
			self._dialog = RadioDialog(
				gui.mainFrame,
				self._manager,
				self._player,
				self._on_station_selected,
				recorder=self._recorder,
				timer_manager=self._timer_manager,
				plugin=self,
				initial_focus=None,
			)
		except Exception:
			log.error("freeAudio: could not build the dialog for the command layer", exc_info=True)
			# Translators: Spoken when a command layer key needs the freeAudio window's controls but they could not be prepared.
			ui.message(_("Could not prepare the freeAudio window."))
			return None
		return self._dialog

	# ------------------------------------------------------------------
	# Commands (same behaviour as the window's key handler)
	# ------------------------------------------------------------------

	def _cl_help(self, gesture=None):
		"""F1: open the add-on guide for the active NVDA language."""
		import languageHandler
		path_root = addonHandler.getCodeAddon().path
		lang = languageHandler.getLanguage()
		short_lang = lang.split("_")[0]
		for path in (
			os.path.join(path_root, "doc", lang, "readme.html"),
			os.path.join(path_root, "doc", short_lang, "readme.html"),
			os.path.join(path_root, "doc", "readme.html"),
		):
			if os.path.isfile(path):
				os.startfile(path)
				return
		# Translators: Spoken if the bundled help document can't be located on disk.
		ui.message(_("Help file not found."))

	def _cl_whats_playing(self, gesture=None):
		self._whats_playing_from_dialog()

	def _cl_pause_resume(self, gesture=None):
		"""F7: plain pause/resume, as in the window."""
		if self._player.is_playing():
			self._player.pause()
			# Translators: Spoken when the command layer pauses playback.
			_notify(_("Paused"))
		elif self._player.has_media():
			self._player.resume()
			# Translators: Spoken when the command layer resumes playback.
			_notify(_("Playing"))

	def _cl_stop(self, gesture=None):
		wx.CallAfter(self._stop_from_dialog)

	def _cl_output_device(self, gesture=None):
		wx.CallAfter(self._request_output_device_selection)

	def _cl_add_bookmark(self, gesture=None):
		self._add_bookmark_at_current()

	def _cl_toggle_equalizer(self, gesture=None):
		dialog = self._cl_dialog()
		if dialog is not None:
			dialog._graphic_eq_panel.toggle_equalizer()

	def _cl_equalizer_preset(self, gesture=None):
		"""Ctrl+P: open the preset chooser (the layer is already closed).

		The chooser belongs to the equalizer panel, which may sit in a hidden
		window, so it is not guaranteed to come up focused. It is also never
		opened twice: pressing Ctrl+P again just brings the open one forward.
		"""
		if self._cl_preset_busy or self._cl_focus_preset_windows():
			return
		dialog = self._cl_dialog()
		if dialog is None:
			return
		self._cl_preset_busy = True
		wx.CallAfter(self._cl_open_preset_chooser, dialog)

	def _cl_open_preset_chooser(self, dialog):
		before = {w.GetHandle() for w in wx.GetTopLevelWindows()}
		# Scheduled before the call: if the chooser is modal, the call below
		# does not return until it is closed, but the event loop keeps
		# running, so this still fires while the chooser is on screen.
		wx.CallLater(150, self._cl_track_preset_windows, before)
		try:
			dialog._graphic_eq_panel.choose_preset_dialog()
		except Exception:
			log.error("freeAudio: could not open the preset chooser", exc_info=True)
		finally:
			self._cl_preset_busy = False

	def _cl_track_preset_windows(self, before):
		self._cl_preset_windows = [
			w for w in wx.GetTopLevelWindows()
			if w.GetHandle() not in before and w.IsShown()
		]
		self._cl_focus_preset_windows()

	def _cl_focus_preset_windows(self):
		"""Raise and focus a preset chooser that is still open; True if any."""
		alive = []
		for w in self._cl_preset_windows:
			try:
				if bool(w) and w.IsShown():
					alive.append(w)
			except Exception:
				pass
		self._cl_preset_windows = alive
		for w in alive:
			try:
				if w.IsIconized():
					w.Iconize(False)
				w.Raise()
				w.SetFocus()
			except Exception:
				pass
		return bool(alive)

	def _cl_toggle_fx(self, gesture, arg):
		dialog = self._cl_dialog()
		if dialog is None:
			return
		# A hidden dialog can be stale if the effects were changed from
		# NVDA's settings; resync the check marks from the player first.
		try:
			active = {x.strip() for x in self._player.get_fx().split(",")}
			for i, key in enumerate(dialog._fx_keys):
				dialog._fx_choice.Check(i, key in active)
		except Exception:
			log.debug("freeAudio: could not resync effect check marks", exc_info=True)
		dialog._toggle_fx_by_index(int(arg))

	# ------------------------------------------------------------------
	# Winamp-style transport
	# ------------------------------------------------------------------

	def _cl_play(self, gesture=None):
		"""X: play. Resumes if paused, or starts the last station."""
		player = self._player
		if player.is_playing():
			# Translators: Spoken when the Play key of the command layer is pressed while something is already playing.
			_notify(_("Already playing"))
		elif player.has_media():
			player.resume()
			# Translators: Spoken when the command layer resumes playback.
			_notify(_("Playing"))
		else:
			self._resume_last_station()

	def _cl_fade_stop(self, gesture=None):
		"""Shift+V: fade the volume out, stop, then restore the volume."""
		if self._cl_fading:
			return
		player = self._player
		if not player.is_playing():
			self.script_stop(gesture)
			return
		start_volume = player.get_volume()
		self._cl_fading = True

		def _restore():
			player.set_volume(start_volume)
			try:
				self._sync_dialog_volume(start_volume)
			except Exception:
				pass

		def _step(i):
			if not self._cl_fading:
				return
			if i >= _FADE_STEPS:
				self._cl_fading = False
				try:
					self.script_stop(None)
				finally:
					# Give the stop a moment so the restored volume is not
					# heard as a blip of the stopped stream.
					wx.CallLater(300, _restore)
				return
			player.set_volume(int(start_volume * (_FADE_STEPS - i) / _FADE_STEPS))
			wx.CallLater(_FADE_INTERVAL_MS, _step, i + 1)

		# Translators: Spoken when the command layer starts fading playback out before stopping.
		_notify(_("Fading out"))
		_step(0)

	def _cl_jump(self, gesture, arg):
		"""Numpad1 / Numpad3: move 10 items back / forward and play."""
		self._cl_move(delta=int(arg))

	def _cl_digit(self, gesture, arg):
		"""1..0: collect an item number, played after a short pause."""
		if len(self._cl_number_buffer) >= _NUMBER_MAX_DIGITS:
			tones.beep(150, 50)
			return
		self._cl_number_buffer += arg
		ui.message(arg)
		if self._cl_number_timer is not None:
			self._cl_number_timer.Stop()
		self._cl_number_timer = wx.CallLater(_NUMBER_ENTRY_DELAY_MS, self._cl_flush_number)

	def _cl_cancel_number(self):
		if self._cl_number_timer is not None:
			try:
				self._cl_number_timer.Stop()
			except Exception:
				pass
		self._cl_number_timer = None
		self._cl_number_buffer = ""

	def _cl_flush_number(self):
		number = int(self._cl_number_buffer or 0)
		self._cl_number_timer = None
		self._cl_number_buffer = ""
		if self._cl_active:
			self._cl_move(number=number)

	def _cl_move(self, delta=0, number=None):
		"""Play another item of whatever is playing.

		delta moves relative to the current item; number (1-based) plays
		that item of the list. The list depends on what is playing: the
		current station list, the podcast's episodes, the audio book
		library, or the jukebox folder's tracks.
		"""
		station = self._player.get_current_station() or {}
		kind = station.get("media_kind")
		try:
			if kind == "podcast":
				self._cl_move_podcast(station, delta, number)
			elif kind == "jukebox":
				self._cl_move_jukebox(station, delta, number)
			elif kind == "audiobook":
				dialog = self._cl_dialog()
				if dialog is None:
					return
				books = dialog._merged_library_books()
				new = self._cl_target(dialog._getem_current_book_index(books), delta, len(books), number)
				if new is not None:
					dialog._getem_library_ctrl.SetSelection(new)
					dialog._on_getem_library_selected(None)
					dialog._play_getem_book(books[new])
			else:
				stations = self._stations
				new = self._cl_target(self._current_index, delta, len(stations), number)
				if new is not None:
					self._on_station_selected(stations[new], stations, new, announce=True)
		except Exception:
			log.error("freeAudio: command layer item move failed", exc_info=True)

	def _cl_move_podcast(self, station, delta, number):
		"""Move within the episodes of the podcast that is actually playing.

		The feed is taken from the playing episode itself, not from the
		dialog's selection, which can point at another podcast after
		Shift+F3 / Shift+F4 or after browsing. A typed number is matched
		against the episodes' own numbers; only feeds without numbered
		episodes fall back to the position in the (unfiltered) list.
		"""
		dialog = self._cl_dialog()
		if dialog is None:
			return
		feed_url = station.get("podcast_feed_url")
		feed = next(
			(f for f in dialog._podcast_manager.get_feeds() if f.url == feed_url),
			None,
		) if feed_url else None
		episodes = list(feed.episodes) if feed is not None else []
		playing_url = station.get("url") or station.get("podcast_resume_key")
		current = next((i for i, ep in enumerate(episodes) if ep.url == playing_url), -1)
		if number is not None and any(ep.number is not None for ep in episodes):
			# A typed number is the episode's own number, as in the feed
			# ("episode 12"), not its position in the list.
			new = next(
				(i for i, ep in enumerate(episodes) if ep.number is not None and str(ep.number) == str(number)),
				None,
			)
			if new is None:
				# Translators: Spoken when a typed episode number does not exist in the playing podcast; %d is the number.
				ui.message(_("No episode %d") % number)
				return
		else:
			# 10-item jumps, and feeds whose episodes carry no numbers,
			# work by position in the list.
			new = self._cl_target(current, delta, len(episodes), number)
			if new is None:
				return
		episode = episodes[new]
		# Same station dict the window builds in _on_episode_play().
		station_dict = episode.to_dict()
		station_dict["podcast_feed_url"] = feed.url
		if feed.author:
			station_dict["podcast_author"] = feed.author
		if feed.audio_profile:
			station_dict["station_audio"] = feed.audio_profile
		if episode.title and episode.title != feed.title:
			station_dict["name"] = "%s \u2014 %s" % (feed.title, episode.title)
		else:
			station_dict["name"] = feed.title
		self._on_station_selected(station_dict, [station_dict], 0, announce=True)

	def _cl_move_jukebox(self, station, delta, number):
		"""Move within the folder that is actually playing.

		Shift+F3 / Shift+F4 (and the automatic advance) change the playing
		jukebox entry without touching the dialog's track list, so that list
		can describe an older folder. The playing folder and track are taken
		from the player's own station instead, and the track is started the
		same way a jukebox entry's own shortcut starts it.
		"""
		from . import jukebox
		folder = station.get("jukebox_folder_path")
		manager = jukebox.JukeboxManager()
		entry = next((e for e in manager.get_entries() if e.path == folder), None) if folder else None
		tracks = entry.tracks() if entry is not None else []
		current = station.get("jukebox_track_index")
		if not isinstance(current, int) or not (0 <= current < len(tracks)):
			saved = self._player.get_jukebox_folder_position(folder) if folder else None
			current = saved[0] if saved else -1
		new = self._cl_target(current, delta, len(tracks), number)
		if new is None:
			return
		track = tracks[new]
		station_dict = track.to_dict()
		profile = manager.get_track_profile(track.path)
		if profile:
			station_dict["station_audio"] = profile
		station_dict["jukebox_folder_path"] = folder
		station_dict["jukebox_track_index"] = new
		self._play_station(station_dict)

	@staticmethod
	def _cl_target(current, delta, count, number=None):
		"""Index to move to (clamped), or None after announcing why not."""
		if number is not None:
			if 1 <= number <= count:
				return number - 1
			# Translators: Spoken when an item number typed in the command layer is not in the list; %d is the number.
			ui.message(_("No item %d") % number)
			return None
		if count <= 0:
			# Translators: Spoken when the command layer's 10-item jump has no list to move in.
			ui.message(_("Nothing to jump to"))
			return None
		if current is None or current < 0 or current == wx.NOT_FOUND:
			return 0 if delta > 0 else count - 1
		new = max(0, min(count - 1, current + delta))
		if new == current:
			if delta > 0:
				# Translators: Spoken when the 10-item jump forward is pressed on the last item.
				ui.message(_("Already at the last item"))
			else:
				# Translators: Spoken when the 10-item jump back is pressed on the first item.
				ui.message(_("Already at the first item"))
			return None
		return new

	# ------------------------------------------------------------------
	# Extras
	# ------------------------------------------------------------------

	def _cl_toggle_mute(self, gesture=None):
		"""M: mute / unmute without touching the saved volume setting."""
		player = self._player
		volume = player.get_volume()
		saved = self._cl_premute_volume
		if volume == 0:
			restore = saved or config.conf["freeAudio"].get("volume", 100) or 100
			self._cl_premute_volume = None
			player.set_volume(restore)
			# Translators: Spoken when the command layer unmutes the freeAudio output.
			_notify(_("Unmuted"))
			self._cl_sync_volume(restore)
		else:
			self._cl_premute_volume = volume
			player.set_volume(0)
			# Translators: Spoken when the command layer mutes the freeAudio output.
			_notify(_("Muted"))
			self._cl_sync_volume(0)

	def _cl_sync_volume(self, volume):
		try:
			self._sync_dialog_volume(volume)
		except Exception:
			pass

	def _cl_toggle_notifications(self, gesture=None):
		"""N: toggle the add-on's 'mute notifications' setting."""
		conf = config.conf["freeAudio"]
		muted = not conf.get("mute_notifications", False)
		conf["mute_notifications"] = muted
		# Spoken with ui.message on purpose: it must be heard even when
		# the notifications have just been muted.
		if muted:
			# Translators: Spoken when the command layer turns freeAudio notifications off.
			ui.message(_("Notifications muted"))
		else:
			# Translators: Spoken when the command layer turns freeAudio notifications on.
			ui.message(_("Notifications unmuted"))
