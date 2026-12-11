# -*- coding: utf-8 -*-
"""Keyboard-accessible eleven-band graphic equalizer page with presets."""
import time
import wx
import config
import ui
import addonHandler
from gui import nvdaControls
from .graphicEqConfig import GRAPHIC_EQ_KEYS, normalize_graphic_eq_gains
from .graphicEqPresets import PresetStore
addonHandler.initTranslation()

FREQUENCIES = (32, 64, 125, 250, 500, 1000, 2000, 4000, 8000, 12000, 16000)


class GainAccessible(wx.Accessible):

	def GetValue(self, childId):
		if childId == 0:
			# Translators: Value spoken for an equalizer band slider. %+d is the gain in decibels with an explicit sign, e.g. "+5 dB" or "-3 dB".
			return wx.ACC_OK, _("%+d dB") % self.GetWindow().GetValue()
		return wx.ACC_NOT_IMPLEMENTED, ""


def _builtin_names():
	"""Translated display names of the built-in presets, keyed by preset id."""
	return {
		# Translators: Equalizer preset name: every band at 0 dB.
		"flat": _("Flat"),
		# Translators: Equalizer preset name for classical music.
		"classical": _("Classical"),
		# Translators: Equalizer preset name for club music.
		"club": _("Club"),
		# Translators: Equalizer preset name for dance music.
		"dance": _("Dance"),
		# Translators: Equalizer preset name that emphasizes low frequencies.
		"bass_boost": _("Bass Boost"),
		# Translators: Equalizer preset name that emphasizes high frequencies.
		"treble_boost": _("Treble Boost"),
		# Translators: Equalizer preset name tuned for listening with headphones.
		"headphones": _("Headphones"),
		# Translators: Equalizer preset name for live concert recordings.
		"live": _("Live"),
		# Translators: Equalizer preset name for party music (boosted lows and highs).
		"party": _("Party"),
		# Translators: Equalizer preset name for pop music.
		"pop": _("Pop"),
		# Translators: Equalizer preset name for reggae music.
		"reggae": _("Reggae"),
		# Translators: Equalizer preset name for rock music.
		"rock": _("Rock"),
		# Translators: Equalizer preset name for ska music.
		"ska": _("Ska"),
		# Translators: Equalizer preset name for quiet, soft music.
		"soft": _("Soft"),
		# Translators: Equalizer preset name for techno music.
		"techno": _("Techno"),
		# Translators: Equalizer preset name for spoken word such as podcasts and audio books (less rumble, clearer voices).
		"speech": _("Speech"),
	}


class EqualizerPanel(wx.Panel):
	_updating_sliders = False

	def __init__(self, parent, player):
		super().__init__(parent)
		self.player = player
		self.store = PresetStore()
		self._names = _builtin_names()
		self._items = []
		self._active_id = None  # id of the selected preset; None means Custom
		self._custom_gains = None
		self._menu_time = 0.0
		section = config.conf["freeAudio"]
		sizer = wx.BoxSizer(wx.VERTICAL)
		# Translators: Label of the checkbox that turns the eleven-band graphic equalizer on or off.
		self.toggle = wx.CheckBox(self, label=_("Equalizer On/Off"))
		self.toggle.SetValue(section["graphic_eq_enabled"])
		self.toggle.Bind(wx.EVT_CHECKBOX, self.on_toggle)
		sizer.Add(self.toggle, 0, wx.ALL, 6)
		preset_row = wx.BoxSizer(wx.HORIZONTAL)
		# Translators: Label of the equalizer list for choosing a ready-made set of band gains.
		preset_label = _("Preset:")
		preset_row.Add(wx.StaticText(self, label=preset_label), 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 8)
		self.preset_choice = wx.Choice(self, choices=[])
		self.preset_choice.SetName(preset_label)
		self.preset_choice.Bind(wx.EVT_CHOICE, self.on_preset)
		self.preset_choice.Bind(wx.EVT_CONTEXT_MENU, self.on_preset_context)
		self.preset_choice.Bind(wx.EVT_KEY_DOWN, self.on_preset_key)
		preset_row.Add(self.preset_choice, 0)
		sizer.Add(preset_row, 0, wx.LEFT | wx.RIGHT | wx.BOTTOM, 6)
		self.sliders = []
		for i, freq in enumerate(FREQUENCIES):
			row = wx.BoxSizer(wx.HORIZONTAL)
			# Translators: Label (and accessible name) of one equalizer band slider. %g is the band's centre frequency in hertz, e.g. "64 Hz" or "12000 Hz".
			label = _("%g Hz") % freq
			row.Add(wx.StaticText(self, label=label), 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 8)
			slider = nvdaControls.EnhancedInputSlider(self, value=section.get(GRAPHIC_EQ_KEYS[i], 0), minValue=-20, maxValue=20, style=wx.SL_HORIZONTAL)
			slider.SetName(label)
			slider.SetLineSize(1)
			slider.SetPageSize(3)
			slider.SetAccessible(GainAccessible(slider))
			slider.Bind(wx.EVT_SLIDER, lambda event, band=i: self.on_gain(event, band))
			self.sliders.append(slider)
			row.Add(slider, 1, wx.EXPAND)
			sizer.Add(row, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, 6)
		self.SetSizer(sizer)
		self.sync_from_player()
		self.reload_presets(select_matching=True)

	# ---- applying values
	def current_gains(self):
		return tuple(slider.GetValue() for slider in self.sliders)

	def apply(self):
		self.player.set_graphic_eq(self.toggle.GetValue(), [slider.GetValue() for slider in self.sliders])
		self.sync_from_player()

	def _load_gains(self, gains):
		"""Put gains on the sliders and in the configuration (without applying them)."""
		section = config.conf["freeAudio"]
		for i, (slider, gain) in enumerate(zip(self.sliders, normalize_graphic_eq_gains(gains))):
			self._set_slider(slider, int(gain))
			section[GRAPHIC_EQ_KEYS[i]] = int(gain)

	def on_toggle(self, event):
		enabled = self.toggle.GetValue()
		config.conf["freeAudio"]["graphic_eq_enabled"] = enabled
		self.apply()
		ui.message(
			# Translators: Spoken when the equalizer is turned on with the checkbox.
			_("Equalizer enabled") if enabled else
			# Translators: Spoken when the equalizer is turned off with the checkbox.
			_("Equalizer disabled")
		)

	def toggle_equalizer(self):
		"""Flip the equalizer on or off (Ctrl+E), whichever tab is showing."""
		self.toggle.SetValue(not self.toggle.GetValue())
		self.on_toggle(None)

	def _set_slider(self, slider, value):
		"""Set a slider from code without running on_gain.

		EnhancedInputSlider.SetValue() sends a slider event of its own so
		that its keyboard handling works; for programmatic updates that
		would write config and re-apply the curve a second time.
		"""
		self._updating_sliders = True
		try:
			slider.SetValue(value)
		finally:
			self._updating_sliders = False

	def on_gain(self, event, band):
		if self._updating_sliders:
			return
		value = self.sliders[band].GetValue()
		config.conf["freeAudio"][GRAPHIC_EQ_KEYS[band]] = value
		self.apply()
		if self._active_id is None:
			self._custom_gains = self.current_gains()
		self._refresh_choice()
		# The native value event exposes dB through GainAccessible. A separate
		# ui.message would announce the same adjustment a second time.

	def sync_from_player(self):
		"""Display applied station values without writing global config/events."""
		current = getattr(self.player, "_graphic_eq", None)
		if current is None:
			return
		enabled, gains = current
		if self.toggle.GetValue() != enabled:
			self.toggle.SetValue(enabled)
		changed = False
		for slider, gain in zip(self.sliders, normalize_graphic_eq_gains(gains)):
			if slider.GetValue() != int(gain):
				self._set_slider(slider, int(gain))
				changed = True
		if changed and hasattr(self, "preset_choice") and self._items:
			# The curve was replaced from outside (for example a station profile).
			self._select_matching()

	# ---- the preset list
	def _item_by_id(self, item_id):
		for item in self._items:
			if item.id == item_id:
				return item
		return None

	def _active_item(self):
		return self._item_by_id(self._active_id) if self._active_id is not None else None

	def _is_modified(self):
		item = self._active_item()
		return item is not None and tuple(item.gains) != self.current_gains()

	def _select_matching(self):
		"""Select the preset equal to the sliders, or Custom."""
		match = self.store.find_matching(self.current_gains(), self._names)
		self._active_id = match.id if match is not None else None
		if match is None:
			self._custom_gains = self.current_gains()
		self._refresh_choice()

	def reload_presets(self, select_matching=False):
		self._items = self.store.items(self._names)
		if self._active_id is not None and self._item_by_id(self._active_id) is None:
			self._active_id = None
		choice = self.preset_choice
		choice.Freeze()
		try:
			choice.Clear()
			# Translators: First entry of the equalizer Preset list; shown when the sliders do not match any preset.
			choice.Append(_("Custom"))
			for item in self._items:
				choice.Append(item.name)
		finally:
			choice.Thaw()
		if select_matching:
			self._select_matching()
		else:
			self._refresh_choice()

	def _refresh_choice(self):
		"""Show the active preset (marked when edited) or Custom."""
		choice = self.preset_choice
		modified = self._is_modified()
		selection = 0
		for index, item in enumerate(self._items, 1):
			label = item.name
			if item.id == self._active_id:
				selection = index
				if modified:
					# Translators: Name of an equalizer preset whose band values were changed after it was selected. %s is the preset name.
					label = _("%s (modified)") % item.name
			if choice.GetString(index) != label:
				choice.SetString(index, label)
		if choice.GetSelection() != selection:
			choice.SetSelection(selection)

	def select_item(self, item):
		"""Make item the active preset and apply its curve."""
		self._active_id = item.id
		self._load_gains(item.gains)
		section = config.conf["freeAudio"]
		if not self.toggle.GetValue():
			# A preset has no audible effect while the equalizer is off.
			self.toggle.SetValue(True)
			section["graphic_eq_enabled"] = True
			ui.message(_("Equalizer enabled"))
		self.apply()
		self._refresh_choice()

	def on_preset(self, event):
		selection = self.preset_choice.GetSelection()
		if selection <= 0:
			if self._active_id is None:
				return
			# Back to Custom: bring back the last hand-made curve unless the
			# preset was edited, in which case the edits are the custom curve.
			if not self._is_modified() and self._custom_gains is not None:
				self._load_gains(self._custom_gains)
				self.apply()
			self._active_id = None
			self._custom_gains = self.current_gains()
			self._refresh_choice()
			return
		if selection - 1 < len(self._items):
			self.select_item(self._items[selection - 1])

	def choose_preset_dialog(self):
		"""Pick a preset from a dialog (Ctrl+P), whichever tab is showing."""
		if not self._items:
			return
		names = [item.name for item in self._items]
		dialog = wx.SingleChoiceDialog(
			self.GetTopLevelParent(),
			# Translators: Prompt of the dialog for choosing an equalizer preset.
			_("Preset:"),
			# Translators: Title of the dialog for choosing an equalizer preset.
			_("Choose Preset"),
			names,
		)
		active = self._active_item()
		dialog.SetSelection(self._items.index(active) if active is not None else 0)
		try:
			if dialog.ShowModal() != wx.ID_OK:
				return
			item = self._items[dialog.GetSelection()]
		finally:
			dialog.Destroy()
		self.select_item(item)
		ui.message(item.name)

	# ---- saving, deleting
	def _store_failed(self, error):
		# Translators: Spoken when the equalizer presets could not be written to disk. %s is the error text.
		ui.message(_("Could not save presets: %s") % error)

	def save_current(self):
		"""Ctrl+S: store the sliders in the selected preset (Save As when Custom)."""
		item = self._active_item()
		if item is None:
			self.save_as()
			return
		try:
			self.store.save_over(item.id, self.current_gains())
		except (OSError, ValueError) as e:
			self._store_failed(e)
			return
		self.reload_presets()
		# Translators: Spoken after an equalizer preset was saved. %s is the preset name.
		ui.message(_("Preset saved: %s") % item.name)

	def save_as(self):
		"""Ctrl+Shift+S: store the sliders under a name, as a new preset or over an existing one."""
		active = self._active_item()
		dialog = wx.TextEntryDialog(
			self.GetTopLevelParent(),
			# Translators: Prompt of the dialog that asks for the name of an equalizer preset.
			_("Preset name:"),
			# Translators: Title of the dialog for saving the equalizer sliders as a preset under a new name.
			_("Save Preset As"),
			active.name if active is not None else "",
		)
		try:
			if dialog.ShowModal() != wx.ID_OK:
				return
			name = dialog.GetValue().strip()
		finally:
			dialog.Destroy()
		if not name:
			return
		gains = self.current_gains()
		existing = self.store.find_by_name(name, self._names)
		try:
			if existing is not None:
				if existing.id != self._active_id:
					answer = wx.MessageBox(
						# Translators: Question shown when saving an equalizer preset under a name that is already taken. %s is the preset name.
						_('A preset named "%s" already exists. Replace it?') % existing.name,
						_("Save Preset As"),
						wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION,
						self.GetTopLevelParent(),
					)
					if answer != wx.YES:
						return
				new_id = self.store.save_over(existing.id, gains)
				name = existing.name
			else:
				new_id = self.store.save_as_user(name, gains)
		except (OSError, ValueError) as e:
			self._store_failed(e)
			return
		self._active_id = new_id
		self.reload_presets()
		ui.message(_("Preset saved: %s") % name)

	def delete_preset(self):
		item = self._active_item()
		if item is None:
			return
		answer = wx.MessageBox(
			# Translators: Question shown before deleting an equalizer preset. %s is the preset name.
			_('Delete preset "%s"?') % item.name,
			_("&Delete Preset").replace("&", ""),
			wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION,
			self.GetTopLevelParent(),
		)
		if answer != wx.YES:
			return
		try:
			self.store.delete(item.id)
		except OSError as e:
			self._store_failed(e)
			return
		self._active_id = None
		self._custom_gains = self.current_gains()
		self.reload_presets()
		# Translators: Spoken after an equalizer preset was deleted. %s is the preset name.
		ui.message(_("Preset deleted: %s") % item.name)

	def restore_defaults(self):
		answer = wx.MessageBox(
			# Translators: Question shown before restoring the built-in equalizer presets.
			_("Restore the built-in presets? Changes you made to them are lost and deleted ones come back. Presets you created are kept."),
			_("&Restore Default Presets").replace("&", ""),
			wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION,
			self.GetTopLevelParent(),
		)
		if answer != wx.YES:
			return
		try:
			self.store.restore_defaults()
		except OSError as e:
			self._store_failed(e)
			return
		self.reload_presets(select_matching=self._active_id is None)
		# Translators: Spoken after the built-in equalizer presets were restored.
		ui.message(_("Default presets restored"))

	# ---- keys and menu
	def handle_key(self, event):
		"""Equalizer page shortcuts; returns True when the key was used."""
		if event.ControlDown() and not event.AltDown() and event.GetKeyCode() == ord("S"):
			if event.ShiftDown():
				self.save_as()
			else:
				self.save_current()
			return True
		return False

	def on_preset_key(self, event):
		key = event.GetKeyCode()
		if key == wx.WXK_WINDOWS_MENU or (key == wx.WXK_F10 and event.ShiftDown()):
			self.show_preset_menu()
			return
		event.Skip()

	def on_preset_context(self, event):
		self.show_preset_menu()

	def show_preset_menu(self):
		# The menu key can raise both a key event and a context-menu event.
		now = time.monotonic()
		if now - self._menu_time < 0.5:
			return
		self._menu_time = now
		menu = wx.Menu()
		# Translators: Equalizer preset menu item; the part after the tab is the keyboard shortcut and must stay as is.
		save_item = menu.Append(wx.ID_ANY, _("&Save Preset") + "\tCtrl+S")
		# Translators: Equalizer preset menu item; the part after the tab is the keyboard shortcut and must stay as is.
		save_as_item = menu.Append(wx.ID_ANY, _("Save Preset &As...") + "\tCtrl+Shift+S")
		# Translators: Equalizer preset menu item that deletes the selected preset.
		delete_item = menu.Append(wx.ID_ANY, _("&Delete Preset"))
		menu.AppendSeparator()
		# Translators: Equalizer preset menu item that brings back the built-in presets.
		restore_item = menu.Append(wx.ID_ANY, _("&Restore Default Presets"))
		delete_item.Enable(self._active_item() is not None)
		self.Bind(wx.EVT_MENU, lambda e: self.save_current(), save_item)
		self.Bind(wx.EVT_MENU, lambda e: self.save_as(), save_as_item)
		self.Bind(wx.EVT_MENU, lambda e: self.delete_preset(), delete_item)
		self.Bind(wx.EVT_MENU, lambda e: self.restore_defaults(), restore_item)
		try:
			self.preset_choice.PopupMenu(menu)
		finally:
			menu.Destroy()
