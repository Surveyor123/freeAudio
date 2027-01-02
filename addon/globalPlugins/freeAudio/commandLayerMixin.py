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
* NumLock turns on number entry: the numpad digits (Ins is 0) type an item
  number, as the digit row does. Shift+digit on the digit row types a group
  number; tapping Shift alone while a number is being typed, on the numpad
  or the digit row, switches between item numbers and group numbers (and
  says which). It ends when the number is played, on Esc, on NumLock again, or after a few idle seconds; the numpad keys then
  work as before. The NumLock key does not reach Windows in the layer.
* Enter opens the station browser on the tab of the active list (the one
  Home / End / Alt+1..5 last selected, else the playing kind of item) and
  puts the keyboard on the playing item of that list, if there is one.
* Alt+1..5 select the kind of item (stations, favourites, podcasts, audio
  books, jukebox) directly; Home / End step through the same list.
* Numpad / and * seek back and forward in small steps.
* Modifier-only key presses, the system volume and media keys (volume
  up/down, mute, play/pause, stop, next, previous) and NVDA+F12 (time and
  date) pass straight through and leave the layer open.
* Every other key closes the layer and then does its normal job, as if
  the layer had never been on (a letter types, Alt+Tab switches, an
  NVDA command runs).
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
import threading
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
from .playbackCoreMixin import _is_unsplit_book, _virtual_part_count, _virtual_part_index

addonHandler.initTranslation()
# Same fallback the dialog uses when ngettext was not injected.
ngettext = globals().get("ngettext", lambda s, p, n: s if n == 1 else p)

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
		("kb:shift+f3", "_cl_group:-1", False),
		("kb:shift+f4", "_cl_group:1", False),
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
		("kb:numpad5", "script_whatsPlaying", _DOUBLE),
		("kb:x", "_cl_play", False),
		("kb:c", "script_pauseResume", False),
		("kb:space", "script_pauseResume", False),
		("kb:numpad0", "script_pauseResume", False),
		("kb:v", "_cl_stop_item", False),
		("kb:shift+v", "_cl_fade_stop", False),
		("kb:b", "script_navNextItem", False),
		("kb:numpad6", "script_navNextItem", False),
		("kb:numpad1", "_cl_jump:-10", False),
		("kb:numpad3", "_cl_jump:10", False),
		("kb:leftArrow", "script_timeshiftRewind", False),
		("kb:rightArrow", "script_timeshiftForward", False),
		("kb:alt+leftArrow", "script_timeshiftRewindFine", False),
		("kb:alt+rightArrow", "script_timeshiftForwardFine", False),
		("kb:numpadDivide", "script_timeshiftRewindFine", False),
		("kb:numpadMultiply", "script_timeshiftForwardFine", False),
		("kb:control+leftArrow", "script_navPrevItem", False),
		("kb:control+rightArrow", "script_navNextItem", False),
		("kb:shift+leftArrow", "script_transposeDown", False),
		("kb:shift+rightArrow", "script_transposeUp", False),
		("kb:s", "script_navPrevGroup", False),
		("kb:d", "script_navNextGroup", False),
		("kb:numpad7", "_cl_group:-1", False),
		("kb:numpad9", "_cl_group:1", False),
		("kb:numpad8", "script_volumeUp", False),
		("kb:numpad2", "script_volumeDown", False),
		("kb:pageUp", "script_playbackRateUp", False),
		("kb:pageDown", "script_playbackRateDown", False),
		("kb:upArrow", "script_volumeUp", False),
		("kb:downArrow", "script_volumeDown", False),

		# --- Extras for keys that were still free ---
		("kb:m", "_cl_toggle_mute", False),
		("kb:n", "_cl_toggle_notifications", False),
		("kb:l", "script_openLibrary", True),
		("kb:a", "script_addToFavorites", False),
		("kb:q", "script_forceMusicRecognition", False),
		("kb:control+m", "script_mirrorAudio", True),
		("kb:shift+m", "script_toggleObligato", True),

		# --- Switching the kind of item that is played ---
		("kb:home", "_cl_source:-1", False),
		("kb:end", "_cl_source:1", False),
		("kb:numpadMinus", "_cl_source:-1", False),
		("kb:numpadPlus", "_cl_source:1", False),
		# Alt+1..5 go straight to the kinds of item Home / End step through,
		# in the same order as _SOURCES.
		("kb:alt+1", "_cl_source_to:0", False),
		("kb:alt+2", "_cl_source_to:1", False),
		("kb:alt+3", "_cl_source_to:2", False),
		("kb:alt+4", "_cl_source_to:3", False),
		("kb:alt+5", "_cl_source_to:4", False),

		# --- Opening the station browser on the active list ---
		("kb:enter", "_cl_open_browser", False),
		("kb:numpadEnter", "_cl_open_browser", False),

		# NumLock: the numpad digits type an item number for a moment.
		("kb:numLock", "_cl_numlock", False),

		# --- Leaving the layer ---
		("kb:escape", "_cl_escape", False),
	]
	# 1..9, 0: type an item number; after a short pause that item is played.
	# With Shift held the number picks a group-level item instead (a podcast,
	# a jukebox entry, an audio book). Tapping Shift alone while
	# a number is being typed does the same (see _cl_shift_tap).
	for digit in "1234567890":
		cmds.append(("kb:" + digit, "_cl_digit:" + digit, False))
		cmds.append(("kb:shift+" + digit, "_cl_digit:" + digit + ":group", False))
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

# Keys that pass through to NVDA without closing the layer.
_PASSTHROUGH_GESTURES = ("kb:nvda+f12",)
_passthrough_cache = None


def _passthrough_identifiers():
	global _passthrough_cache
	if _passthrough_cache is None:
		idents = set()
		for gesture in _PASSTHROUGH_GESTURES:
			try:
				idents.add(inputCore.normalizeGestureIdentifier(gesture))
			except Exception:
				log.warning("freeAudio: bad pass-through gesture %r", gesture, exc_info=True)
		_passthrough_cache = frozenset(idents)
	return _passthrough_cache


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


# Windows virtual-key codes of the system volume and media keys: mute, volume
# down, volume up, next track, previous track, stop, play/pause. They pass
# through to the system and keep the layer open.
_SYSTEM_MEDIA_VKS = frozenset(range(0xAD, 0xB4))

# How long after a double-press key the layer stays closed but still treats
# further presses of that same key as part of the multi-press (triple etc.).
_MULTI_PRESS_WINDOW = 0.7

# Pause after the last typed digit before the typed item number is played.
_NUMBER_ENTRY_DELAY_MS = 1200
_NUMBER_MAX_DIGITS = 5

# Home / End cycle through these kinds of item; the one left selected for
# this long is started.
_SOURCES = ("stations", "favorites", "podcasts", "audiobooks", "jukebox")
_SOURCE_SWITCH_DELAY_MS = 1000

# With NumLock off, the numpad keys send navigation/editing keys instead of
# digits (they are not "extended", unlike the separate navigation block).
# Virtual-key code -> the numpad digit it stands for. Numpad 5 sends VK_CLEAR;
# Numpad 0 sends VK_INSERT.
_NUMPAD_NAV_VKS = {
	0x23: 1,  # End
	0x28: 2,  # Down
	0x22: 3,  # Page Down
	0x25: 4,  # Left
	0x0C: 5,  # Clear
	0x27: 6,  # Right
	0x24: 7,  # Home
	0x26: 8,  # Up
	0x21: 9,  # Page Up
	0x2D: 0,  # Insert
}

# NumLock-on virtual-key codes for the keypad digits.
_NUMPAD_DIGIT_VKS = {0x60 + digit: digit for digit in range(10)}

# NVDA adds NumLock as a gesture modifier for these keys when NumLock is on.
_NUMPAD_OPERATOR_VKS = {
	0x6A: "Multiply",
	0x6B: "Plus",   # Add
	0x6D: "Minus",  # Subtract
	0x6F: "Divide",
}

# How long number entry started with NumLock waits for the first digit.
_NUMPAD_ENTRY_IDLE_MS = 4000
_numpad_entry_cache = None
_NUMLOCK_IDENT = "kb:numlock"

# Virtual-key codes of Shift (either side). During number entry, tapping
# Shift alone switches between item numbers and group numbers.
_SHIFT_VKS = frozenset((0x10, 0xA0, 0xA1))
# While Shift is held it repeats; the key's release is polled this often.
_SHIFT_POLL_MS = 40
_SHIFT_POLL_MAX = 250
# The announcement waits this long, so that nothing NVDA does for the key
# press itself can cut it off.
_SHIFT_SPEECH_DELAY_MS = 120


def _numpad_entry_digits():
	"""Normalised numpad identifier -> argument of _cl_digit, for number
	entry. Group numbers are chosen by tapping Shift (_cl_shift_tap)."""
	global _numpad_entry_cache
	if _numpad_entry_cache is None:
		table = {}
		for digit in range(10):
			try:
				table[inputCore.normalizeGestureIdentifier("kb:numpad%d" % digit)] = str(digit)
			except Exception:
				log.warning("freeAudio: bad numpad digit %d", digit, exc_info=True)
		_numpad_entry_cache = table
	return _numpad_entry_cache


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
	_cl_source_pending = None
	_cl_source_timer = None
	_cl_number_buffer = ""
	_cl_number_group = False
	_cl_number_timer = None
	_cl_numpad_entry = False
	_cl_shift_down = False
	_cl_shift_used = False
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
		_notify(_("Command layer on"))

	def _cl_exit(self, announce=False):
		if not self._cl_active:
			return
		self._cl_active = False
		self._cl_cancel_number()
		self._cl_cancel_source()
		tones.beep(440, 40)
		if announce:
			# Translators: Spoken when the freeAudio command layer is turned off.
			_notify(_("Command layer off"))

	def _cl_escape(self, gesture=None):
		self._cl_exit(announce=True)

	def _cl_unbound(self, gesture=None):
		"""Swallow the key of a layer command that is not available."""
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
			if getattr(gesture, "vkCode", None) in _SHIFT_VKS:
				self._cl_shift_tap()
			return parent(gesture)
		if not isinstance(gesture, keyboardHandler.KeyboardInputGesture):
			return parent(gesture)
		# A key pressed while Shift is held makes it a modifier, not a tap.
		self._cl_shift_used = True

		# The gesture the user assigned to the layer toggle always works,
		# even if it is a plain key that would otherwise be swallowed.
		base = parent(gesture)
		if base is not None and getattr(base, "__name__", "") == "script_commandLayer":
			return base

		if getattr(gesture, "vkCode", None) in _SYSTEM_MEDIA_VKS:
			return base

		try:
			identifiers = gesture.normalizedIdentifiers
		except Exception:
			return base
		table = _command_table()
		# Checked first: with NumLock off the numpad 4 key also looks like the
		# Left arrow key, which has a different meaning.
		identifiers = self._cl_numpad_identifiers(gesture, identifiers) + tuple(identifiers)
		if _NUMLOCK_IDENT in identifiers:
			# The layer swallows NumLock, so NVDA's own "num lock on/off"
			# would only repeat a state that did not change.
			gesture.reportExtra = lambda: None
		if self._cl_numpad_entry:
			digits = _numpad_entry_digits()
			for identifier in identifiers:
				arg = digits.get(identifier)
				if arg is not None:
					self._cl_pending_ident = identifier
					return self._cl_make_script("_cl_digit:" + arg, False)
		for identifier in identifiers:
			entry = table.get(identifier)
			if entry is not None:
				self._cl_pending_ident = identifier
				return self._cl_make_script(*entry)

		# NVDA+F12 (time, pressed twice: date) works without leaving the layer.
		if _passthrough_identifiers().intersection(identifiers):
			return base

		# Any other key closes the layer, then does what it normally does.
		self._cl_exit()
		return base

	@staticmethod
	def _cl_numpad_identifiers(gesture, identifiers):
		"""Canonical numpad identifier, regardless of NumLock state.

		NumLock-off digit keys arrive as navigation/editing virtual keys. With
		NumLock on, digits have their own virtual keys, while NVDA marks keypad
		plus/minus with a NumLock modifier. Normalize these to the same physical
		key names used by the command table.
		"""
		vk_code = getattr(gesture, "vkCode", None)
		if vk_code in _NUMPAD_DIGIT_VKS:
			key_name = "numpad%d" % _NUMPAD_DIGIT_VKS[vk_code]
			drop_numlock = False
		elif vk_code in _NUMPAD_OPERATOR_VKS:
			key_name = "numpad%s" % _NUMPAD_OPERATOR_VKS[vk_code]
			drop_numlock = True
		else:
			digit = _NUMPAD_NAV_VKS.get(vk_code)
			if digit is None or getattr(gesture, "isExtended", True):
				return ()
			key_name = "numpad%d" % digit
			drop_numlock = False
		try:
			base = next(i for i in reversed(identifiers) if i.startswith("kb:"))
		except StopIteration:
			return ()
		parts = base.split(":", 1)[1].split("+")
		modifiers = parts[:-1]
		if drop_numlock:
			modifiers = [modifier for modifier in modifiers if modifier != "numlock"]
		prefix = "kb:" + ("+".join(modifiers) + "+" if modifiers else "")
		try:
			return (inputCore.normalizeGestureIdentifier(prefix + key_name),)
		except Exception:
			return ()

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
			identifiers = gesture.normalizedIdentifiers
			identifiers = self._cl_numpad_identifiers(gesture, identifiers) + tuple(identifiers)
			if ident not in identifiers:
				return None
		except Exception:
			return None
		entry = _command_table().get(ident)
		if entry is None or entry[1] != _DOUBLE:
			return None
		self._cl_pending_ident = ident
		return self._cl_make_script(*entry)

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
		"""X: play the item from its beginning.

		A podcast episode, audio book part or jukebox track starts over
		whether it is playing, paused or stopped. Radio has no beginning:
		it resumes if paused, is left alone if playing, and starts again if
		stopped. Pause / resume stays on C and Space.
		"""
		player = self._player
		station = self._cl_station()
		if station.get("media_kind") in ("podcast", "audiobook", "jukebox"):
			self._cl_stopped = None
			if player.has_media():
				# Stop first: that saves the position, which is dropped next.
				self._cancel_pending_play()
				self._pending_station = None
				player.stop(save_buffer=True)
			self._cl_forget_positions(station)
			self._play_station(station)
		elif player.is_playing():
			# Translators: Spoken when the Play key of the command layer is pressed while something is already playing.
			_notify(_("Already playing"))
		elif player.has_media():
			player.resume()
			# Translators: Spoken when the command layer resumes playback.
			_notify(_("Playing"))
		else:
			stopped = self._cl_stopped_station()
			self._cl_stopped = None
			if stopped:
				self._play_station(stopped)
			else:
				self._resume_last_station()

	_cl_stopped = None

	def _cl_stopped_station(self):
		"""The item stopped with V / Shift+V, while nothing else has been
		played since, else None."""
		stopped = self._cl_stopped
		if stopped and stopped[0] == self._play_token and not self._player.has_media():
			return stopped[1]
		return None

	def _cl_station(self):
		"""The playing item, or the one stopped with V; {} if neither."""
		if self._player.has_media():
			return self._player.get_current_station() or {}
		return self._cl_stopped_station() or {}

	def _nav_dispatch(self, gesture, direction, group):
		"""F3/F4 and friends also work on an item stopped with V: they
		move from it to the previous / next one and start that."""
		station = self._cl_stopped_station()
		if station is None:
			return super()._nav_dispatch(gesture, direction, group)
		kind = station.get("media_kind")
		try:
			if kind == "podcast":
				if group:
					self._nav_podcast_feed(station, direction)
				else:
					self._nav_podcast_episode(station, direction)
			elif kind == "audiobook":
				if group:
					self._nav_audiobook_book(station, direction)
				else:
					self._nav_audiobook_part(station, direction)
			elif kind == "jukebox":
				if group:
					self._nav_jukebox_entry(station, direction)
				else:
					self._nav_jukebox_track(station, direction)
			else:
				self._nav_station(station, direction)
		except Exception:
			log.error("freeAudio: navigation from a stopped item failed", exc_info=True)

	def _cl_forget_positions(self, station):
		"""Drop the saved resume position of a podcast / audio book / jukebox item."""
		if not station:
			return
		keys = [k for k in (
			station.get("url"), station.get("url_resolved"),
			station.get("podcast_resume_key"),
		) if k]
		if not keys:
			return
		try:
			self._player.clear_podcast_positions(list(dict.fromkeys(keys)))
		except Exception:
			pass

	def _cl_stop_item(self, gesture=None):
		"""V: stop what is playing, without stopping the freeAudio service.

		Unlike the global Stop command this keeps recordings running, asks
		no question, says nothing and keeps the station list, so X can start the same
		item again - from the beginning for podcasts, audio books and
		jukebox tracks.
		"""
		player = self._player
		station = None
		try:
			station = player.get_current_station()
		except Exception:
			pass
		self._cancel_pending_internet_check()
		self._cancel_pending_play()
		self._pending_station = None
		self._play_token += 1
		player.stop(save_buffer=True)
		if station:
			# Forget the position only after the stop, which saves it.
			self._cl_forget_positions(station)
			self._cl_stopped = (self._play_token, station)

	def _cl_fade_stop(self, gesture=None):
		"""Shift+V: fade the volume out, stop, then restore the volume."""
		if self._cl_fading:
			return
		player = self._player
		if not player.is_playing():
			self._cl_stop_item(gesture)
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
					self._cl_stop_item(None)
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
		digit, _sep, mode = arg.partition(":")
		if len(self._cl_number_buffer) >= _NUMBER_MAX_DIGITS:
			tones.beep(150, 50)
			return
		self._cl_number_buffer += digit
		# Shift held on any digit makes the whole number a group-level number.
		self._cl_number_group = self._cl_number_group or mode == "group"
		ui.message(digit)
		if self._cl_number_timer is not None:
			self._cl_number_timer.Stop()
		self._cl_number_timer = wx.CallLater(_NUMBER_ENTRY_DELAY_MS, self._cl_flush_number)

	def _cl_numlock(self, gesture=None):
		"""NumLock: turn number entry with the numpad digits on or off."""
		if self._cl_numpad_entry:
			self._cl_cancel_number()
			# Translators: Spoken when the command layer's numpad number entry (started with NumLock) is turned off.
			ui.message(_("Number entry off"))
			return
		self._cl_numpad_entry = True
		if self._cl_number_timer is not None:
			self._cl_number_timer.Stop()
		# Without a digit the entry ends by itself, so the numpad keys never
		# stay stuck as digits.
		self._cl_number_timer = wx.CallLater(_NUMPAD_ENTRY_IDLE_MS, self._cl_flush_number)
		# Translators: Spoken when the command layer's numpad number entry is turned on with NumLock; the numpad digits then type an item number.
		ui.message(_("Number entry"))

	def _cl_shift_tap(self):
		"""Shift pressed. Pressed and released on its own while a number is
		being typed (digit row or numpad number entry), it switches between
		item numbers and group numbers (a podcast, jukebox entry or audio
		book part) for that number and says which one is on; see
		_cl_poll_shift_release. Used with another key (Shift+digit,
		Shift+F3...) it is just a modifier and changes nothing here.

		Called from getScript() for the Shift key itself, which still goes
		on to Windows as usual. Holding Shift repeats the key; the repeats
		are ignored until the release has been seen.
		"""
		if self._cl_shift_down:
			return
		self._cl_shift_down = True
		self._cl_shift_used = False
		wx.CallLater(_SHIFT_POLL_MS, self._cl_poll_shift_release, 0)

	def _cl_toggle_number_kind(self):
		self._cl_number_group = not self._cl_number_group
		if self._cl_number_timer is not None:
			self._cl_number_timer.Stop()
			delay = _NUMBER_ENTRY_DELAY_MS if self._cl_number_buffer else _NUMPAD_ENTRY_IDLE_MS
			self._cl_number_timer = wx.CallLater(delay, self._cl_flush_number)
		group = self._cl_number_group
		# A tone first (speech can be cut off by the key press), then the words.
		tones.beep(1100 if group else 600, 40)
		wx.CallLater(_SHIFT_SPEECH_DELAY_MS, self._cl_say_number_kind, group)

	@staticmethod
	def _cl_say_number_kind(group):
		if group:
			# Translators: Spoken in the command layer's number entry when Shift is tapped and the number being typed will pick a group-level item (a podcast, a jukebox entry, an audio book).
			_notify(_("Group number"))
		else:
			# Translators: Spoken in the command layer's number entry when Shift is tapped again and the number being typed will pick an item of the current list.
			_notify(_("Item number"))

	def _cl_poll_shift_release(self, count):
		try:
			# Straight from ctypes: NVDA's winUser.user32 is deprecated and
			# logged a warning on every poll.
			import ctypes
			down = bool(ctypes.windll.user32.GetAsyncKeyState(0x10) & 0x8000)
		except Exception:
			down = False
		if down and count < _SHIFT_POLL_MAX:
			wx.CallLater(_SHIFT_POLL_MS, self._cl_poll_shift_release, count + 1)
			return
		self._cl_shift_down = False
		if (not down and not self._cl_shift_used and self._cl_active
				and (self._cl_numpad_entry or self._cl_number_buffer)):
			self._cl_toggle_number_kind()

	def _cl_cancel_number(self):
		self._cl_numpad_entry = False
		if self._cl_number_timer is not None:
			try:
				self._cl_number_timer.Stop()
			except Exception:
				pass
		self._cl_number_timer = None
		self._cl_number_buffer = ""
		self._cl_number_group = False

	def _cl_flush_number(self):
		if not self._cl_number_buffer:
			# Number entry timed out without a digit.
			self._cl_cancel_number()
			return
		self._cl_numpad_entry = False
		number = int(self._cl_number_buffer)
		group = self._cl_number_group
		self._cl_number_timer = None
		self._cl_number_buffer = ""
		self._cl_number_group = False
		if self._cl_active:
			self._cl_move(number=number, group=group)

	def _cl_move(self, delta=0, number=None, group=False):
		"""Play another item of whatever is playing.

		delta moves relative to the current item; number (1-based) plays
		that item of the list. The list depends on what is playing: the
		current station list, the podcast's episodes, the audio book's
		parts, or the jukebox folder's tracks.

		With group=True (Shift held while typing the number) the number
		picks a group-level item instead: the Nth subscribed podcast, the
		Nth jukebox entry, or the Nth audio book of the library.
		Radio has no groups, so it behaves as without Shift.
		"""
		station = self._cl_station()
		kind = station.get("media_kind")
		try:
			if group and number is not None and kind in ("podcast", "jukebox", "audiobook"):
				self._cl_play_group_number(kind, station, number)
			elif kind == "podcast":
				self._cl_move_podcast(station, delta, number)
			elif kind == "jukebox":
				self._cl_move_jukebox(station, delta, number)
			elif kind == "audiobook":
				self._cl_move_audiobook_part(station, delta, number)
			else:
				stations = self._stations
				new = self._cl_target(self._current_index, delta, len(stations), number)
				if new is not None:
					self._on_station_selected(stations[new], stations, new, announce=True)
		except Exception:
			log.error("freeAudio: command layer item move failed", exc_info=True)

	def _cl_group(self, gesture, arg):
		"""Shift+F3/F4: move to the previous/next group-level item.

		For podcasts, use the command layer's feed-refresh path too, so a feed
		whose episodes have not been loaded yet can still be started here.
		Other media keep the shared global navigation behaviour.
		"""
		delta = int(arg)
		station = self._cl_station()
		if station.get("media_kind") == "podcast":
			self._cl_move_podcast_feed(station, delta)
		elif delta < 0:
			self.script_navPrevGroup(gesture)
		else:
			self.script_navNextGroup(gesture)

	# ------------------------------------------------------------------
	# Home / End: switch the kind of item that is played
	# ------------------------------------------------------------------

	@staticmethod
	def _cl_source_label(source):
		return {
			# These reuse the Station Browser's tab labels, so they are
			# already translated.
			# Translators: Tab label for the main catalog browser (all stations from Radio Browser/TuneIn/iHeart, searchable).
			"stations": _("All Stations"),
			"favorites": _("Favourites"),
			"podcasts": _("Podcasts"),
			"audiobooks": _("Audio Books"),
			"jukebox": _("Jukebox"),
		}[source]

	@staticmethod
	def _cl_station_index(station, stations):
		"""Index of station in stations (matched by id or URL), or -1."""
		fields = ("stationuuid", "url", "url_resolved")
		wanted = {station.get(f) for f in fields} - {None, ""}
		for i, other in enumerate(stations):
			if wanted & ({other.get(f) for f in fields} - {None, ""}):
				return i
		return -1

	def _cl_playing_source(self):
		"""Which of _SOURCES the playing item belongs to, or None."""
		station = self._cl_station()
		if not station:
			return None
		kind = station.get("media_kind")
		if kind == "podcast":
			return "podcasts"
		if kind == "audiobook":
			return "audiobooks"
		if kind == "jukebox":
			return "jukebox"
		if self._cl_playing_list_is_favorites(station):
			return "favorites"
		return "stations"

	def _cl_playing_list_is_favorites(self, station):
		"""True when the playing station was started from a favourites list,
		false when from All Stations. A favourite played from All Stations
		still belongs to the All Stations list: F3/F4 and typed numbers move
		in it. Decided by the list the player is stepping through
		(self._stations), compared with all favourites and each category's
		list. With no such list (e.g. the last station resumed at startup)
		a favourite counts as one."""
		from .favoriteCategories import station_key
		stations = list(self._stations or [])
		if not stations:
			return self._cl_station_index(station, self._manager.get_favorites()) >= 0
		keys = [station_key(s) for s in stations]
		cats = self._manager.favorite_categories
		candidates = [self._manager.get_favorites()]
		candidates += [cats.stations(cid) for cid, _name in cats.categories()]
		return any(keys == [station_key(s) for s in lst] for lst in candidates)

	def _cl_remember_playing(self):
		"""Remember what is playing, to come back to it with Home / End."""
		source = self._cl_playing_source()
		if source is None:
			return
		station = self._cl_station()
		memory = self.__dict__.setdefault("_cl_memory", {})
		if source in ("stations", "favorites"):
			memory[source] = dict(station)
		elif source == "podcasts":
			memory[source] = (station.get("podcast_feed_url"), station.get("url"))
		elif source == "audiobooks":
			memory[source] = station.get("getem_detail_url")
		else:
			memory[source] = station.get("jukebox_folder_path")

	def _cl_source_count(self, source):
		try:
			if source == "favorites":
				return len(self._manager.get_category_favorites())
			dialog = self._cl_dialog()
			if dialog is None:
				return 0
			if source == "stations":
				return len(dialog._stations or [])
			if source == "podcasts":
				return len(dialog._podcast_manager.get_feeds())
			if source == "audiobooks":
				return len(dialog._merged_library_books())
			from . import jukebox
			return len(jukebox.JukeboxManager().get_entries())
		except Exception:
			log.debug("freeAudio: could not count items of %s", source, exc_info=True)
			return 0

	def _cl_source(self, gesture, arg):
		"""Home / End: step through the kinds of item; the one left selected
		for a moment is started, so cycling past a kind plays nothing."""
		step = int(arg)
		if self._cl_source_pending is None:
			current = self._cl_playing_source()
			if current is None:
				index = 0 if step > 0 else len(_SOURCES) - 1
			else:
				index = (_SOURCES.index(current) + step) % len(_SOURCES)
		else:
			index = (self._cl_source_pending + step) % len(_SOURCES)
		self._cl_select_source(index)

	def _cl_source_to(self, gesture, arg):
		"""Alt+1..5: select one of the kinds of item directly. Like Home /
		End, it is started after a moment, so a wrong key can be corrected."""
		self._cl_select_source(int(arg))

	def _cl_select_source(self, index):
		self._cl_source_pending = index
		source = _SOURCES[index]
		count = self._cl_source_count(source)
		# Translators: Plural forms spoken in the command layer when stepping through kinds of item with Home / End; %(name)s is the kind and %(count)d how many items it has.
		ui.message(ngettext(
			"%(name)s, %(count)d item",
			"%(name)s, %(count)d items",
			count,
		) % {"name": self._cl_source_label(source), "count": count})
		if self._cl_source_timer is not None:
			self._cl_source_timer.Stop()
		self._cl_source_timer = wx.CallLater(_SOURCE_SWITCH_DELAY_MS, self._cl_activate_source)

	def _cl_cancel_source(self):
		if self._cl_source_timer is not None:
			try:
				self._cl_source_timer.Stop()
			except Exception:
				pass
		self._cl_source_timer = None
		self._cl_source_pending = None

	def _cl_activate_source(self):
		index = self._cl_source_pending
		self._cl_source_timer = None
		self._cl_source_pending = None
		if index is None or not self._cl_active:
			return
		source = _SOURCES[index]
		if source == self._cl_playing_source():
			return
		try:
			self._cl_remember_playing()
			self._cl_start_source(source)
		except Exception:
			log.error("freeAudio: could not switch to %s", source, exc_info=True)

	def _cl_start_source(self, source):
		"""Play the item of this kind that was played last this session,
		or else the first one of its list."""
		memory = self.__dict__.setdefault("_cl_memory", {})
		remembered = memory.get(source)
		if source in ("stations", "favorites"):
			if source == "favorites":
				stations = list(self._manager.get_category_favorites())
			else:
				dialog = self._cl_dialog()
				stations = list(dialog._stations or []) if dialog else []
			# The playing station is already in this list (a favourite
			# started from All Stations, or the other way round): keep it
			# playing and only make this the list F3/F4 and typed numbers
			# move in. Restarting it would interrupt the sound.
			playing = self._player.get_current_station() or {}
			if self._player.has_media() and not playing.get("media_kind"):
				here = self._cl_station_index(playing, stations)
				if here >= 0:
					self._stations = stations
					self._current_index = here
					return
			index = self._cl_station_index(remembered, stations) if remembered else -1
			if index < 0:
				if stations:
					index = 0
				elif remembered:
					stations, index = [remembered], 0
				else:
					# Translators: Spoken when Home / End switches to a kind of item whose list is empty.
					ui.message(_("Nothing to play in this list"))
					return
			self._on_station_selected(stations[index], stations, index, announce=True)
			return
		dialog = self._cl_dialog()
		if dialog is None:
			return
		if source == "podcasts":
			if remembered and remembered[0]:
				feed = next((f for f in dialog._podcast_manager.get_feeds() if f.url == remembered[0]), None)
				episode = next((e for e in feed.episodes if e.url == remembered[1]), None) if feed else None
				if episode is not None:
					self._cl_play_episode(feed, episode)
					return
			self._cl_play_group_number("podcast", {}, 1)
		elif source == "audiobooks":
			books = dialog._merged_library_books()
			if not books:
				ui.message(_("Nothing to play in this list"))
				return
			index = next((i for i, b in enumerate(books) if remembered and b.detail_url == remembered), 0)
			dialog._getem_library_ctrl.SetSelection(index)
			dialog._on_getem_library_selected(None)
			dialog._play_getem_book(books[index])
		else:
			from . import jukebox
			entries = jukebox.JukeboxManager().get_entries()
			if not entries:
				ui.message(_("Nothing to play in this list"))
				return
			index = next((i for i, e in enumerate(entries) if remembered and e.path == remembered), 0)
			self._cl_play_jukebox_entry(dialog, entries[index])

	def _cl_play_jukebox_entry(self, dialog, entry):
		"""Play a jukebox entry; a folder resumes where it was last played."""
		tracks = entry.tracks()
		if not tracks:
			# Translators: Spoken when trying to play a podcast, jukebox or library entry that has nothing playable.
			ui.message(_("No playable audio in this item."))
			return
		if entry.kind == "folder":
			start = 0
			saved = self._player.get_jukebox_folder_position(entry.path)
			if saved is not None and 0 <= saved[0] < len(tracks):
				start = saved[0]
			dialog._play_jukebox_folder_track(entry, tracks, start)
		else:
			dialog._play_jukebox_track(tracks[0])

	def _cl_play_group_number(self, kind, station, number):
		"""Shift+digits: the Nth podcast, jukebox entry or audio book."""
		dialog = self._cl_dialog()
		if dialog is None:
			return
		if kind == "podcast":
			feeds = dialog._podcast_manager.get_feeds()
			new = self._cl_target(-1, 0, len(feeds), number)
			if new is None:
				return
			# As with Ctrl+Win+Shift+F3 / F4: its first listed episode.
			self._cl_with_episodes(dialog, feeds[new], lambda f: self._cl_play_episode(f, f.episodes[0]))
		elif kind == "jukebox":
			from . import jukebox
			entries = jukebox.JukeboxManager().get_entries()
			new = self._cl_target(-1, 0, len(entries), number)
			if new is None:
				return
			self._cl_play_jukebox_entry(dialog, entries[new])
		elif kind == "audiobook":
			books = dialog._merged_library_books()
			new = self._cl_target(-1, 0, len(books), number)
			if new is None:
				return
			dialog._getem_library_ctrl.SetSelection(new)
			dialog._on_getem_library_selected(None)
			dialog._play_getem_book(books[new])

	def _cl_move_audiobook_part(self, station, delta, number):
		"""Move within the parts of the playing audio book. A single-file
		book is moved through in 30-minute parts."""
		if _is_unsplit_book(station):
			if not self._player.has_media():
				self._play_station(station)
				return
			state = self._virtual_part_position()
			if state is None or not _virtual_part_count(state[1]):
				# Translators: Spoken when part navigation is used while the audio book is still loading.
				ui.message(_("The book is not ready yet"))
				return
			position, length = state
			new = self._cl_target(
				_virtual_part_index(position), delta, _virtual_part_count(length), number)
			if new is not None:
				self._seek_to_virtual_part(new, position, length)
			return
		dialog = self._cl_dialog()
		if dialog is None:
			return
		detail_url = station.get("getem_detail_url")
		book = next(
			(b for b in dialog._merged_library_books() if b.detail_url == detail_url),
			None,
		) if detail_url else None
		if book is None:
			# Translators: Spoken when the command layer's 10-item jump has no list to move in.
			ui.message(_("Nothing to jump to"))
			return
		new = self._cl_target(
			station.get("getem_chapter_index"), delta, len(book.chapters), number)
		if new is not None:
			dialog._start_getem_chapter(book, new)

	def _cl_move_podcast_feed(self, station, delta):
		"""Play the previous/next subscribed podcast's first episode."""
		dialog = self._cl_dialog()
		if dialog is None:
			return
		feeds = dialog._podcast_manager.get_feeds()
		if not feeds:
			# Translators: Spoken when the command layer's group navigation has no podcast feeds to move in.
			ui.message(_("Nothing to jump to"))
			return
		feed_url = (
			station.get("podcast_feed_url")
			or config.conf["freeAudio"].get("last_station_podcast_feed_url", "")
			or ""
		).strip()
		current = next((i for i, feed in enumerate(feeds) if feed.url == feed_url), -1)
		if current < 0:
			new = 0 if delta > 0 else len(feeds) - 1
		else:
			new = current + delta
			if new < 0:
				# Translators: Spoken when Shift+F3 is pressed on the first podcast feed.
				ui.message(_("Already at first feed"))
				return
			if new >= len(feeds):
				# Translators: Spoken when Shift+F4 is pressed on the last podcast feed.
				ui.message(_("Already at last feed"))
				return
		feed = feeds[new]
		self._cl_with_episodes(
			dialog,
			feed,
			lambda updated: self._cl_play_episode(updated, updated.episodes[0]),
		)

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
		if feed is not None and not feed.episodes:
			self._cl_with_episodes(dialog, feed, lambda f: self._cl_move_podcast(station, delta, number))
			return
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
		self._cl_play_episode(feed, episodes[new])

	def _cl_with_episodes(self, dialog, feed, then):
		"""Call then(feed) once the feed has episodes.

		A subscribed feed only has episodes after it has been fetched in
		this session (the window fetches them when the Podcasts tab is
		opened), so a feed that has none yet is refreshed first, in the
		background, and then(feed) runs when that is done.
		"""
		if feed.episodes:
			then(feed)
			return
		manager = dialog._podcast_manager
		# Translators: Spoken when refreshing a single feed; %s is the feed title.
		ui.message(_("Refreshing feed: %s") % feed.title)

		def _work():
			try:
				updated, error = manager.refresh_feed(feed.url)
			except Exception as e:
				updated, error = None, e
			wx.CallAfter(_done, updated, error)

		def _done(updated, error):
			if error:
				# Translators: Spoken when refreshing a podcast feed fails; %s is the underlying error.
				ui.message(_("Refresh failed: %s") % error)
				return
			target = updated or next((f for f in manager.get_feeds() if f.url == feed.url), feed)
			if not target.episodes:
				ui.message(_("No playable audio in this item."))
				return
			then(target)

		threading.Thread(target=_work, daemon=True).start()

	def _cl_play_episode(self, feed, episode):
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
	# Enter: open the station browser on the active list
	# ------------------------------------------------------------------

	def _cl_open_browser(self, gesture=None):
		"""Enter: open the browser window on the tab of the active list.

		The active list is the kind of item Home / End / Alt+1..5 have just
		selected (its start is cancelled), else the kind that is playing,
		else All Stations. The layer is closed first, so the window gets
		its keys. When the playing item belongs to that list, the keyboard
		ends up on it.
		"""
		pending = self._cl_source_pending
		source = _SOURCES[pending] if pending is not None else (self._cl_playing_source() or "stations")
		self._cl_exit()
		focus = {
			"stations": "search",
			"favorites": "favorites",
			"podcasts": "podcasts",
			"audiobooks": "audiobooks",
			"jukebox": "jukebox",
		}[source]
		playing = self._cl_playing_source() == source

		def _open():
			self._open_dialog(focus=focus)
			if playing:
				request = getattr(self, "_dialog_focus_request", None)
				# After the tab and focus _open_dialog() sets up, and its
				# refresh work, which would otherwise take the focus back.
				wx.CallLater(120, self._cl_focus_playing, source, request)

		wx.CallAfter(_open)

	def _cl_focus_playing(self, source, request):
		"""Select the playing item in the browser's list for *source* and
		focus it. Best effort: if the item cannot be found, whatever the
		window focused when it opened is left alone."""
		dialog = getattr(self, "_dialog", None)
		try:
			if (not dialog or not dialog.IsShown()
					or getattr(self, "_dialog_focus_request", None) is not request):
				return
			station = self._cl_station()
			target = self._cl_select_playing(dialog, source, station)
			if target is not None:
				target.SetFocus()
		except Exception:
			log.debug("freeAudio: could not focus the playing item", exc_info=True)

	def _cl_select_playing(self, dialog, source, station):
		"""Select the playing item in the list for *source*; returns the
		list control to focus, or None when the item is not in it."""
		from .favoriteCategories import station_key
		if source in ("stations", "favorites"):
			key = station_key(station)
			if not key:
				return None
			if source == "favorites":
				items, ctrl = getattr(dialog, "_fav_filtered", None) or [], dialog._fav_list
			else:
				items, ctrl = getattr(dialog, "_stations", None) or [], dialog._all_list
			index = next((i for i, s in enumerate(items) if station_key(s) == key), -1)
			if index < 0:
				return None
			ctrl.SetSelection(index)
			return ctrl
		if source == "podcasts":
			feeds = dialog._podcast_manager.get_feeds()
			feed_url = station.get("podcast_feed_url")
			index = next((i for i, f in enumerate(feeds) if f.url == feed_url), -1)
			if index < 0:
				return None
			dialog._podcast_list.SetSelection(index)
			dialog._on_podcast_selected(None)
			keys = {k for k in (station.get("url"), station.get("podcast_resume_key")) if k}
			episodes = getattr(dialog, "_episode_filtered", None) or []
			position = next((i for i, ep in enumerate(episodes) if ep.url in keys), -1)
			if position < 0:
				return dialog._podcast_list
			dialog._episode_list.SetSelection(position)
			return dialog._episode_list
		if source == "audiobooks":
			books = dialog._merged_library_books()
			detail_url = station.get("getem_detail_url")
			index = next((i for i, b in enumerate(books) if b.detail_url == detail_url), -1) if detail_url else -1
			if index < 0:
				return None
			dialog._getem_library_ctrl.SetSelection(index)
			dialog._on_getem_library_selected(None)
			return dialog._getem_library_ctrl
		# jukebox
		entries = dialog._jukebox_manager.get_entries()
		folder = station.get("jukebox_folder_path")
		url = station.get("url") or ""
		index = next((i for i, e in enumerate(entries) if e.path == (folder or url)), -1)
		if index < 0:
			return None
		dialog._jukebox_list.SetSelection(index)
		dialog._on_jukebox_entry_selected(None)
		track = station.get("jukebox_track_index")
		tracks = getattr(dialog, "_jukebox_selected_tracks", None) or []
		if folder and isinstance(track, int) and 0 <= track < len(tracks):
			dialog._jukebox_tracks_list.SetSelection(track)
			return dialog._jukebox_tracks_list
		return dialog._jukebox_list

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
