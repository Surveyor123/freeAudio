# -*- coding: utf-8 -*-
"""Keyboard-accessible eleven-band graphic equalizer page."""
import wx
import config
import ui
import addonHandler
from .graphicEqConfig import GRAPHIC_EQ_KEYS, normalize_graphic_eq_gains
addonHandler.initTranslation()

FREQUENCIES = (32, 64, 125, 250, 500, 1000, 2000, 4000, 8000, 12000, 16000)


class GainAccessible(wx.Accessible):

	def GetValue(self, childId):
		if childId == 0:
			# Translators: Value spoken for an equalizer band slider. %+d is the gain in decibels with an explicit sign, e.g. "+5 dB" or "-3 dB".
			return wx.ACC_OK, _("%+d dB") % self.GetWindow().GetValue()
		return wx.ACC_NOT_IMPLEMENTED, ""


class EqualizerPanel(wx.Panel):

	def __init__(self, parent, player):
		super().__init__(parent)
		self.player = player
		section = config.conf["freeAudio"]
		sizer = wx.BoxSizer(wx.VERTICAL)
		# Translators: Label of the checkbox that turns the eleven-band graphic equalizer on or off.
		self.toggle = wx.CheckBox(self, label=_("Equalizer On/Off"))
		self.toggle.SetValue(section["graphic_eq_enabled"])
		self.toggle.Bind(wx.EVT_CHECKBOX, self.on_toggle)
		sizer.Add(self.toggle, 0, wx.ALL, 6)
		self.sliders = []
		for i, freq in enumerate(FREQUENCIES):
			row = wx.BoxSizer(wx.HORIZONTAL)
			# Translators: Label (and accessible name) of one equalizer band slider. %g is the band's centre frequency in hertz, e.g. "64 Hz" or "12000 Hz".
			label = _("%g Hz") % freq
			row.Add(wx.StaticText(self, label=label), 0, wx.ALIGN_CENTER_VERTICAL | wx.RIGHT, 8)
			slider = wx.Slider(self, value=section.get(GRAPHIC_EQ_KEYS[i], 0), minValue=-20, maxValue=20, style=wx.SL_HORIZONTAL)
			slider.SetName(label)
			slider.SetLineSize(1)
			slider.SetPageSize(1)
			slider.SetAccessible(GainAccessible(slider))
			slider.Bind(wx.EVT_SLIDER, lambda event, band=i: self.on_gain(event, band))
			self.sliders.append(slider)
			row.Add(slider, 1, wx.EXPAND)
			sizer.Add(row, 0, wx.EXPAND | wx.LEFT | wx.RIGHT, 6)
		buttons = wx.BoxSizer(wx.HORIZONTAL)
		for label, handler in (
			# Translators: Label of the equalizer button that sets every band back to 0 dB.
			(_("Reset"), self.on_reset),
			# Translators: Label of the equalizer button that saves the equalizer settings to the configuration.
			(_("Save"), self.on_save),
		):
			button = wx.Button(self, label=label)
			button.Bind(wx.EVT_BUTTON, handler)
			buttons.Add(button, 0, wx.ALL, 6)
		sizer.Add(buttons)
		self.SetSizer(sizer)
		self.sync_from_player()

	def apply(self):
		self.player.set_graphic_eq(self.toggle.GetValue(), [slider.GetValue() for slider in self.sliders])
		self.sync_from_player()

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

	def on_gain(self, event, band):
		value = self.sliders[band].GetValue()
		config.conf["freeAudio"][GRAPHIC_EQ_KEYS[band]] = value
		self.apply()
		# The native value event exposes dB through GainAccessible. A separate
		# ui.message would announce the same adjustment a second time.

	def on_reset(self, event):
		for i, slider in enumerate(self.sliders):
			slider.SetValue(0)
			config.conf["freeAudio"][GRAPHIC_EQ_KEYS[i]] = 0
		self.apply()
		# Translators: Spoken after the Reset button sets all equalizer bands back to 0 dB.
		ui.message(_("Equalizer reset"))

	def on_save(self, event):
		# Explicit Save commits the curve currently displayed for this station.
		section = config.conf["freeAudio"]
		section["graphic_eq_enabled"] = self.toggle.GetValue()
		for key, slider in zip(GRAPHIC_EQ_KEYS, self.sliders):
			section[key] = slider.GetValue()
		try:
			config.conf.save()
		except Exception:
			# Translators: Spoken when saving the equalizer settings to the configuration fails.
			ui.message(_("Could not save Equalizer settings"))
		else:
			# Translators: Spoken after the equalizer settings were saved to the configuration.
			ui.message(_("Equalizer settings saved"))


	def sync_from_player(self):
		"""Display applied station values without writing global config/events."""
		current = getattr(self.player, "_graphic_eq", None)
		if current is None:
			return
		enabled, gains = current
		if self.toggle.GetValue() != enabled:
			self.toggle.SetValue(enabled)
		for slider, gain in zip(self.sliders, normalize_graphic_eq_gains(gains)):
			if slider.GetValue() != int(gain):
				slider.SetValue(int(gain))
