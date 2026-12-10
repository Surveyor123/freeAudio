# -*- coding: utf-8 -*-
"""Stable configuration keys in ascending graphic-equalizer frequency order."""

# The original 16 kHz band keeps key 8. Key 9 adds 12 kHz without moving
# values in existing NVDA configurations or configuration profiles.
GRAPHIC_EQ_KEYS = tuple("graphic_eq_%d" % index for index in (10, 0, 1, 2, 3, 4, 5, 6, 7, 9, 8))


def get_graphic_eq_gains(section):
	"""Read eleven gains; absent new bands default to zero."""
	return [section.get(key, 0) for key in GRAPHIC_EQ_KEYS]


def normalize_graphic_eq_gains(gains):
	"""Preserve legacy band positions; new bands start flat."""
	values = tuple(gains)
	if len(values) == 9:
		values = values[:8] + (0,) + values[8:]
	if len(values) == 10:
		values = (0,) + values
	if len(values) != 11:
		raise ValueError("Equalizer requires eleven gains (or legacy nine/ten gains)")
	return values


# Equalizer presets (gains in dB for 32, 64, 125, 250, 500, 1000, 2000, 4000,
# 8000, 12000 and 16000 Hz). Except for "flat" and "speech", the curves are the
# classic Winamp 10-band presets (60, 170, 310, 600, 1k, 3k, 6k, 12k, 14k and
# 16k Hz) interpolated onto these bands on a logarithmic frequency axis, with
# values below 60 Hz held flat, then scaled by 0.6 and limited to +/-9 dB because
# the equalizer has no limiter. "flat", "bass_boost", "treble_boost" and "speech"
# are hand-made: Bass Boost and Treble Boost only lift their end of the spectrum
# (up to +9 dB), so Bass Boost always has more bass than Dance. These are only
# the starting points; users can overwrite, delete and add presets
# (see graphicEqPresets.py). "Custom" is not stored here: it is the state shown
# when the sliders do not belong to any preset.
GRAPHIC_EQ_PRESETS = (
	("flat", (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)),
	("classical", (0, 0, 0, 0, 0, 0, 0, -2, -4, -4, -5)),
	("club", (0, 0, 0, 3, 3, 3, 3, 3, 1, 0, 0)),
	("dance", (5, 5, 5, 2, 0, 0, -2, -3, -4, -4, 0)),
	("bass_boost", (9, 9, 8, 6, 4, 2, 0, 0, 0, 0, 0)),
	("treble_boost", (0, 0, 0, 0, 0, 1, 3, 5, 7, 8, 9)),
	("headphones", (2, 3, 5, 4, 0, -1, 0, 1, 4, 5, 8)),
	("live", (-2, -2, -1, 2, 3, 3, 3, 3, 2, 1, 1)),
	("party", (4, 4, 4, 2, 0, 0, 0, 0, 0, 0, 4)),
	("pop", (-1, 0, 2, 4, 5, 3, 1, 0, -1, -1, -1)),
	("reggae", (0, 0, 0, 0, -2, 0, 2, 4, 2, 0, 0)),
	("rock", (5, 5, 3, -1, -4, -2, 1, 3, 6, 7, 7)),
	("ska", (-1, -1, -2, -2, -1, 2, 3, 4, 5, 5, 5)),
	("soft", (2, 2, 1, 0, -1, 0, 2, 3, 5, 5, 7)),
	("techno", (5, 5, 4, 1, -2, -2, -1, 2, 5, 5, 5)),
	("speech", (-6, -6, -4, -2, 0, 2, 3, 3, 1, 0, -2)),
)


def find_graphic_eq_preset(gains):
	"""Return the index in GRAPHIC_EQ_PRESETS whose curve equals gains, or None."""
	try:
		values = tuple(int(g) for g in normalize_graphic_eq_gains(gains))
	except (TypeError, ValueError):
		return None
	for index, (_name, curve) in enumerate(GRAPHIC_EQ_PRESETS):
		if curve == values:
			return index
	return None
