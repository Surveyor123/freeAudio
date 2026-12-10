# -*- coding: utf-8 -*-
"""Storage for the equalizer presets: built-in curves plus the user's changes.

The built-in curves live in graphicEqConfig.GRAPHIC_EQ_PRESETS. The user can
overwrite them, hide them (Delete) and add presets of their own. Only those
changes are stored, in ``freeAudio_eq_presets.json`` next to the other
freeAudio data files, so new versions of the add-on can still ship better
built-in curves for presets the user never touched.
"""
import json
import os

from .graphicEqConfig import GRAPHIC_EQ_PRESETS, normalize_graphic_eq_gains

FILE_NAME = "freeAudio_eq_presets.json"
MIN_GAIN = -20
MAX_GAIN = 20


def default_path():
	import globalVars
	return os.path.join(globalVars.appArgs.configPath, FILE_NAME)


def _clean_gains(gains):
	try:
		values = normalize_graphic_eq_gains([int(g) for g in gains])
	except (TypeError, ValueError):
		return None
	return tuple(max(MIN_GAIN, min(MAX_GAIN, int(g))) for g in values)


class PresetItem(object):
	__slots__ = ("id", "name", "gains", "builtin")

	def __init__(self, id, name, gains, builtin):
		self.id = id
		self.name = name
		self.gains = gains
		self.builtin = builtin


class PresetStore(object):
	"""Built-in presets merged with the user's overrides, deletions and additions."""

	def __init__(self, path=None):
		self.path = path
		self.hidden = []       # ids of built-in presets the user deleted
		self.overrides = {}    # built-in id -> gains the user saved over it
		self.user = []         # [(name, gains)] presets created by the user
		self.load()

	# ---- persistence
	def load(self):
		self.hidden, self.overrides, self.user = [], {}, []
		path = self.path or default_path()
		try:
			with open(path, "r", encoding="utf-8-sig") as f:
				data = json.load(f)
		except (OSError, ValueError):
			return
		if not isinstance(data, dict):
			return
		known = {name for name, _gains in GRAPHIC_EQ_PRESETS}
		hidden = data.get("hidden", [])
		if isinstance(hidden, list):
			self.hidden = [h for h in hidden if h in known]
		overrides = data.get("overrides", {})
		if isinstance(overrides, dict):
			for key, gains in overrides.items():
				cleaned = _clean_gains(gains)
				if key in known and cleaned is not None:
					self.overrides[key] = cleaned
		users = data.get("user", [])
		if isinstance(users, list):
			seen = set()
			for entry in users:
				if not isinstance(entry, dict):
					continue
				name = str(entry.get("name", "")).strip()
				cleaned = _clean_gains(entry.get("gains", ()))
				if name and cleaned is not None and name.casefold() not in seen:
					seen.add(name.casefold())
					self.user.append((name, cleaned))

	def save(self):
		"""Write the file atomically. Raises OSError on failure."""
		path = self.path or default_path()
		data = {
			"version": 1,
			"hidden": list(self.hidden),
			"overrides": {k: list(v) for k, v in self.overrides.items()},
			"user": [{"name": n, "gains": list(g)} for n, g in self.user],
		}
		tmp = path + ".tmp"
		with open(tmp, "w", encoding="utf-8") as f:
			json.dump(data, f, ensure_ascii=False, indent=1)
		os.replace(tmp, path)

	# ---- queries
	def items(self, builtin_names):
		"""Visible presets in display order. builtin_names maps built-in id -> translated name."""
		result = []
		for key, gains in GRAPHIC_EQ_PRESETS:
			if key in self.hidden:
				continue
			result.append(PresetItem(key, builtin_names.get(key, key), self.overrides.get(key, tuple(gains)), True))
		for name, gains in self.user:
			result.append(PresetItem("user:" + name, name, gains, False))
		return result

	def find_by_name(self, name, builtin_names):
		wanted = name.strip().casefold()
		for item in self.items(builtin_names):
			if item.name.casefold() == wanted:
				return item
		return None

	def find_matching(self, gains, builtin_names):
		"""First visible preset whose curve equals gains, or None."""
		cleaned = _clean_gains(gains)
		if cleaned is None:
			return None
		for item in self.items(builtin_names):
			if tuple(item.gains) == cleaned:
				return item
		return None

	# ---- changes (each one persists immediately; OSError propagates)
	def save_over(self, item_id, gains):
		cleaned = _clean_gains(gains)
		if cleaned is None:
			raise ValueError("invalid gains")
		if item_id.startswith("user:"):
			name = item_id[5:]
			self.user = [(n, cleaned if n == name else g) for n, g in self.user]
		else:
			self.overrides[item_id] = cleaned
			if item_id in self.hidden:
				self.hidden.remove(item_id)
		self.save()
		return item_id

	def save_as_user(self, name, gains):
		"""Create (or replace) a preset of the user's own and return its id."""
		name = name.strip()
		cleaned = _clean_gains(gains)
		if not name or cleaned is None:
			raise ValueError("invalid preset")
		for index, (existing, _g) in enumerate(self.user):
			if existing.casefold() == name.casefold():
				self.user[index] = (existing, cleaned)
				self.save()
				return "user:" + existing
		self.user.append((name, cleaned))
		self.save()
		return "user:" + name

	def delete(self, item_id):
		if item_id.startswith("user:"):
			name = item_id[5:]
			self.user = [(n, g) for n, g in self.user if n != name]
		else:
			self.overrides.pop(item_id, None)
			if item_id not in self.hidden:
				self.hidden.append(item_id)
		self.save()

	def restore_defaults(self):
		"""Bring back deleted built-in presets and drop edits to them; user presets stay."""
		self.hidden = []
		self.overrides = {}
		self.save()
