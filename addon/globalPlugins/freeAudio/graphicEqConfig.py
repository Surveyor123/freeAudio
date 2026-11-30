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
