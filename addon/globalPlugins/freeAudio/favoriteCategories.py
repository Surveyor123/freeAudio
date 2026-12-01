"""Reference-only favourite categories. Never writes the legacy station file."""
import copy
import hashlib
import json
import logging
import os
import shutil
import uuid

log = logging.getLogger(__name__)
ALL = "all"


def station_key(station):
    uid = station.get("stationuuid")
    if isinstance(uid, str) and uid.strip():
        return "uuid:" + uid
    url = station.get("url") or station.get("url_resolved")
    if isinstance(url, str) and url.strip():
        return "url:" + hashlib.sha256(url.strip().encode("utf-8")).hexdigest()
    return None


class FavoriteCategories:
    def __init__(self, path, favorites, reconcile_on_load=True):
        self.path = path
        self.favorites = favorites
        self.data = {"version": 1, "selected": ALL, "positions": {}, "categories": []}
        self.load_error = False
        self._preserve_bad = False
        if os.path.exists(path):
            try:
                with open(path, encoding="utf-8-sig") as f:
                    raw = json.load(f)
                self.data = self._validate(raw)
            except (OSError, ValueError, TypeError):
                self.load_error = True
                self._preserve_bad = True
                log.warning("freeAudio: invalid category metadata; using All", exc_info=True)
        # An older compatible add-on may have deleted favourites while this
        # version was not installed. Remove dangling references before new adds.
        try:
            if reconcile_on_load:
                self.reconcile()
        except OSError:
            log.warning("freeAudio: could not reconcile categories", exc_info=True)

    @staticmethod
    def _validate(raw):
        if not isinstance(raw, dict) or raw.get("version") != 1:
            raise ValueError("Unsupported category metadata")
        cats = raw.get("categories", [])
        if not isinstance(cats, list):
            raise ValueError("Invalid categories")
        valid, ids, names = [], {ALL}, {"all"}
        for c in cats:
            if not isinstance(c, dict):
                raise ValueError("Invalid category")
            cid, name, members = c.get("id"), c.get("name"), c.get("members")
            if (not isinstance(cid, str) or not cid or cid in ids
                    or not isinstance(name, str) or not name.strip()
                    or name.strip().casefold() in names or not isinstance(members, list)
                    or any(not isinstance(k, str) for k in members)):
                raise ValueError("Invalid category")
            ids.add(cid)
            names.add(name.strip().casefold())
            valid.append({"id": cid, "name": name.strip(), "members": list(dict.fromkeys(members))})
        positions = raw.get("positions", {})
        if not isinstance(positions, dict):
            raise ValueError("Invalid positions")
        return {"version": 1, "selected": raw.get("selected") if raw.get("selected") in ids else ALL,
                "positions": {k: v for k, v in positions.items() if k in ids and isinstance(v, str)},
                "categories": valid}

    @property
    def selected(self):
        return self.data["selected"]

    def categories(self):
        return [(ALL, "All")] + [(c["id"], c["name"]) for c in self.data["categories"]]

    def name(self, cid=None):
        return dict(self.categories())[cid or self.selected]

    def _category(self, cid):
        if cid == ALL:
            raise ValueError("All cannot be changed")
        return next(c for c in self.data["categories"] if c["id"] == cid)

    def stations(self, cid=None):
        cid = cid or self.selected
        stations = self.favorites()
        if cid == ALL:
            return stations
        lookup = {station_key(s): s for s in stations if station_key(s)}
        return [lookup[k] for k in self._category(cid)["members"] if k in lookup]

    def _commit(self, updated):
        # Persist first. Failed writes leave both the old in-memory state and
        # the previous metadata intact; the original favourites are untouched.
        updated = self._validate(updated)
        tmp = self.path + ".tmp"
        try:
            if self._preserve_bad and os.path.exists(self.path):
                backup = self.path + ".corrupt-" + uuid.uuid4().hex + ".bak"
                shutil.copy2(self.path, backup)
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(updated, f, ensure_ascii=False, indent=2)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, self.path)
        finally:
            if os.path.exists(tmp):
                os.remove(tmp)
        self.data = updated
        self._preserve_bad = False

    def select(self, cid):
        if cid not in dict(self.categories()):
            raise ValueError("Unknown category")
        if cid != self.selected:
            updated = copy.deepcopy(self.data)
            updated["selected"] = cid
            self._commit(updated)

    def remember(self, station):
        key = station_key(station)
        if key and self.data["positions"].get(self.selected) != key:
            updated = copy.deepcopy(self.data)
            updated["positions"][self.selected] = key
            self._commit(updated)

    def position(self):
        return self.data["positions"].get(self.selected)

    def create(self, name):
        updated = copy.deepcopy(self.data)
        cid = uuid.uuid4().hex
        updated["categories"].append({"id": cid, "name": name, "members": []})
        self._commit(updated)
        return cid

    def rename(self, cid, name):
        self._category(cid)
        updated = copy.deepcopy(self.data)
        next(c for c in updated["categories"] if c["id"] == cid)["name"] = name
        self._commit(updated)

    def delete(self, cid):
        self._category(cid)
        updated = copy.deepcopy(self.data)
        updated["categories"] = [c for c in updated["categories"] if c["id"] != cid]
        updated["positions"].pop(cid, None)
        if updated["selected"] == cid:
            updated["selected"] = ALL
        self._commit(updated)

    def move_category(self, cid, direction):
        self._category(cid)
        updated = copy.deepcopy(self.data)
        cats = updated["categories"]
        index = next(i for i, c in enumerate(cats) if c["id"] == cid)
        other = index + direction
        if 0 <= other < len(cats):
            cats[index], cats[other] = cats[other], cats[index]
            self._commit(updated)

    def add(self, cid, keys):
        self._category(cid)
        available = {station_key(s) for s in self.favorites()}
        updated = copy.deepcopy(self.data)
        members = next(c for c in updated["categories"] if c["id"] == cid)["members"]
        before = len(members)
        members.extend(k for k in dict.fromkeys(keys) if k and k in available and k not in members)
        self._commit(updated)
        return len(members) - before

    def move_category_to(self, cid, target):
        """Move a custom category to another custom category's visible slot."""
        self._category(cid)
        self._category(target)
        updated = copy.deepcopy(self.data)
        cats = updated["categories"]
        source_index = next(i for i, c in enumerate(cats) if c["id"] == cid)
        target_index = next(i for i, c in enumerate(cats) if c["id"] == target)
        if source_index != target_index:
            cats.insert(target_index, cats.pop(source_index))
            self._commit(updated)
        return source_index != target_index

    def remove(self, cid, keys):
        self._category(cid)
        keys = set(keys)
        updated = copy.deepcopy(self.data)
        category = next(c for c in updated["categories"] if c["id"] == cid)
        before = len(category["members"])
        category["members"] = [k for k in category["members"] if k not in keys]
        self._commit(updated)
        return before - len(category["members"])

    def reorder(self, stations):
        self._category(self.selected)
        updated = copy.deepcopy(self.data)
        next(c for c in updated["categories"] if c["id"] == self.selected)["members"] = [station_key(s) for s in stations]
        self._commit(updated)

    def reconcile(self):
        available = {station_key(s) for s in self.favorites()}
        updated = copy.deepcopy(self.data)
        for c in updated["categories"]:
            c["members"] = [k for k in c["members"] if k in available]
        updated["positions"] = {cid: k for cid, k in updated["positions"].items() if k in available}
        if updated != self.data:
            self._commit(updated)
