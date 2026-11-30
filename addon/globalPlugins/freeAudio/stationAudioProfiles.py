"""Independent station overrides. Pure data adaptation; no DSP implementation."""
import copy
import math
from .graphicEqConfig import get_graphic_eq_gains, normalize_graphic_eq_gains

SAVE_OPTIONS = (
    ("Volume only", frozenset(("volume",))),
    ("Effects only", frozenset(("effects",))),
    ("Volume and effects", frozenset(("volume", "effects"))),
    ("Equalizer only", frozenset(("equalizer",))),
    ("Volume and equalizer", frozenset(("volume", "equalizer"))),
    ("Volume, equalizer and effects", frozenset(("volume", "equalizer", "effects"))),
)
BOOST_DEFAULTS = {"eq_bass": 9, "eq_treble": 9, "eq_vocal": 6}


def number(value, fallback, low, high):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        return fallback
    return max(low, min(high, value))


def graphic(value, fallback):
    if not isinstance(value, dict):
        return copy.deepcopy(fallback)
    gains = value.get("gains")
    if not isinstance(value.get("enabled"), bool) or not isinstance(gains, (list, tuple)) or len(gains) not in (9, 10, 11):
        return copy.deepcopy(fallback)
    gains = normalize_graphic_eq_gains(gains)
    return {"enabled": value["enabled"], "gains": [number(v, fallback["gains"][i], -20, 20) for i, v in enumerate(gains)]}


def defaults(section):
    return {
        "volume": number(section.get("volume", 100), 100, 0, 200),
        "fx": section.get("audio_fx", "none"),
        "eq_gains": {k: number(section.get("eq_gain_" + k, v), v, -15, 15) for k, v in BOOST_DEFAULTS.items()},
        "graphic_eq": {"enabled": bool(section.get("graphic_eq_enabled", False)),
                       "gains": [number(v, 0, -20, 20) for v in get_graphic_eq_gains(section)]},
    }


def resolve(profile, section):
    """Field presence means an override. Absent groups always use globals.

    Legacy fx + eq_gains are effects and three boost parameters, not the
    ten-band graphic EQ. Keep applying them without destructive migration.
    """
    state = defaults(section)
    profile = profile if isinstance(profile, dict) else {}
    state["volume"] = number(profile.get("volume"), state["volume"], 0, 200)
    if isinstance(profile.get("fx"), str):
        state["fx"] = profile["fx"] or "none"
    boosts = profile.get("eq_gains")
    if isinstance(boosts, dict):
        for key, default in state["eq_gains"].items():
            state["eq_gains"][key] = number(boosts.get(key), default, -15, 15)
    state["graphic_eq"] = graphic(profile.get("graphic_eq"), state["graphic_eq"])
    return state


def capture(player, section):
    """Read live cached player settings, not a previously saved station dict."""
    state = defaults(section)
    state["volume"] = player.get_volume()
    state["fx"] = player.get_fx()
    state["eq_gains"] = {k: player.get_eq_gain(k) for k in BOOST_DEFAULTS}
    enabled, gains = getattr(player, "_graphic_eq", (state["graphic_eq"]["enabled"], state["graphic_eq"]["gains"]))
    state["graphic_eq"] = graphic({"enabled": enabled, "gains": gains}, state["graphic_eq"])
    return state


def merge(existing, fields, state):
    profile = copy.deepcopy(existing) if isinstance(existing, dict) else {}
    if "volume" in fields:
        profile["volume"] = state["volume"]
    if "effects" in fields:
        profile["fx"] = state["fx"]
        profile["eq_gains"] = copy.deepcopy(state["eq_gains"])
    if "equalizer" in fields:
        profile["graphic_eq"] = copy.deepcopy(state["graphic_eq"])
    return profile


def apply(player, state):
    """Use existing setters only, and avoid rebuilding unchanged processing."""
    if player.get_volume() != state["volume"]:
        player.set_volume(state["volume"])
    if player.get_fx() != state["fx"]:
        player.set_fx(state["fx"])
    for band, value in state["eq_gains"].items():
        if player.get_eq_gain(band) != value:
            player.set_eq_gain(band, value)
    eq = state["graphic_eq"]
    current = getattr(player, "_graphic_eq", None)
    desired = (eq["enabled"], tuple(eq["gains"]))
    if current != desired:
        player.set_graphic_eq(*desired)
