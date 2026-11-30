"""Final-audit regressions for live EQ edits and non-destructive favourite loading."""
import json
from pathlib import Path
import tempfile
import types
import unittest
from unittest.mock import Mock, patch
import test_favorite_categories_and_profiles as common

class Value:
    def __init__(self, value): self.value = value
    def GetValue(self): return self.value
    def SetValue(self, value): self.value = value

class LiveEqAudit(unittest.TestCase):
    def setUp(self):
        self.section = {"graphic_eq_enabled": False, **{k: 0 for k in common.GRAPHIC_EQ_KEYS}}
        conf = type("Configuration", (dict,), {"save": Mock()})({"freeAudio": self.section})
        self.config = types.SimpleNamespace(conf=conf)
        class Player:
            _graphic_eq = (True, (3, 7) + (0,) * 9)
            def set_graphic_eq(inner, enabled, gains): inner._graphic_eq = (enabled, tuple(gains))
        self.player = Player()
        ns = {"config": self.config, "get_graphic_eq_gains": common.graphic_config.get_graphic_eq_gains,
              "normalize_graphic_eq_gains": common.graphic_config.normalize_graphic_eq_gains,
              "GRAPHIC_EQ_KEYS": common.GRAPHIC_EQ_KEYS, "ui": types.SimpleNamespace(message=Mock()), "_": lambda s: s}
        funcs = common.methods("graphicEqualizer.py", ("apply", "on_gain", "on_toggle", "on_save", "sync_from_player"), ns)
        self.panel = types.SimpleNamespace(player=self.player, toggle=Value(True), sliders=[Value(v) for v in self.player._graphic_eq[1]])
        for name, fn in funcs.items(): setattr(self.panel, name, types.MethodType(fn, self.panel))
    def test_edit_preserves_other_live_bands_and_enabled_state(self):
        self.panel.sliders[0].SetValue(4)
        self.panel.on_gain(None, 0)
        self.assertEqual(self.player._graphic_eq, (True, (4, 7) + (0,) * 9))
    def test_checkbox_toggle_keeps_station_curve(self):
        self.panel.toggle.SetValue(False)
        self.panel.on_toggle(None)
        self.assertEqual(self.player._graphic_eq, (False, (3, 7) + (0,) * 9))
    def test_save_commits_visible_curve_and_enabled_state(self):
        self.panel.on_save(None)
        self.assertTrue(self.section["graphic_eq_enabled"])
        self.assertEqual(common.graphic_config.get_graphic_eq_gains(self.section), [3, 7] + [0] * 9)
    def test_shortcut_toggles_actual_state_without_replacing_curve(self):
        self.player._graphic_eq = (False, (3, 7) + (0,) * 9)
        self.section["graphic_eq_enabled"] = True
        funcs = common.methods("audioFxMixin.py", ("script_toggleGraphicEqualizer",), {
            "config": self.config, "get_graphic_eq_gains": common.graphic_config.get_graphic_eq_gains,
            "ui": types.SimpleNamespace(message=Mock()), "_": lambda s: s,
            "script": lambda **kw: (lambda fn: fn)})
        obj = types.SimpleNamespace(_player=self.player, _dialog=None)
        funcs["script_toggleGraphicEqualizer"](obj, None)
        self.assertEqual(self.player._graphic_eq, (True, (3, 7) + (0,) * 9))

class FavoriteLoadAudit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.favorites = [common.station(1), common.station(2)]
        self.master = self.root / "freeAudio_favorites.json"
        self.meta = self.root / "favoriteCategories.json"
        store = common.FavoriteCategories(str(self.meta), lambda: self.favorites)
        self.cid = store.create("Saved group");store.add(self.cid, [common.station_key(s) for s in self.favorites])
        self.before = self.meta.read_bytes()
    def manager(self):
        with patch.object(common.manager_module.globalVars.appArgs, "configPath", str(self.root)), patch("threading.Thread.start"):
            return common.StationManager()
    def test_utf8_bom_master_preserves_stations_and_membership(self):
        self.master.write_text(json.dumps(self.favorites), encoding="utf-8-sig")
        manager = self.manager()
        self.assertEqual(manager.get_favorites(), self.favorites)
        self.assertEqual(manager.favorite_categories.stations(self.cid), self.favorites)
    def test_bad_master_cannot_prune_categories_or_be_overwritten(self):
        self.master.write_bytes(b'{invalid-json')
        manager = self.manager()
        self.assertEqual(self.meta.read_bytes(), self.before)
        with patch.object(common.manager_module.globalVars.appArgs, "configPath", str(self.root)):
            manager.add_favorite(common.station(3))
        self.assertEqual(self.master.read_bytes(), b'{invalid-json')
    def test_read_error_keeps_master_and_category_bytes(self):
        self.master.write_text(json.dumps(self.favorites), encoding="utf-8")
        before = self.master.read_bytes()
        import builtins
        original = builtins.open
        def blocked(file, *args, **kwargs):
            if Path(file) == self.master:
                raise PermissionError("simulated read failure")
            return original(file, *args, **kwargs)
        with patch("builtins.open", blocked):
            manager = self.manager()
        self.assertEqual(self.meta.read_bytes(), self.before)
        with patch.object(common.manager_module.globalVars.appArgs, "configPath", str(self.root)):
            manager.add_favorite(common.station(3))
        self.assertEqual(self.master.read_bytes(), before)
    def test_missing_master_does_not_prune_category_metadata_on_load(self):
        self.manager()
        self.assertEqual(self.meta.read_bytes(), self.before)
    def test_valid_empty_master_can_prune_stale_membership(self):
        self.master.write_text('[]', encoding="utf-8")
        manager = self.manager()
        self.assertEqual(manager.favorite_categories.stations(self.cid), [])
        self.assertNotEqual(self.meta.read_bytes(), self.before)

if __name__ == '__main__': unittest.main()
