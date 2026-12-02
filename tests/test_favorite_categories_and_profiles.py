"""Isolated data/navigation/profile regressions; no NVDA, wx, network or audio.

Run: python -m unittest discover -s tests -p test_favorite_categories_and_profiles.py
"""
import ast
import copy
import importlib
import json
from pathlib import Path
import sys
import tempfile
import threading
import types
import unittest
from unittest.mock import Mock, patch

CODE = Path(__file__).resolve().parents[1] / "addon/globalPlugins/freeAudio"
PACKAGE = "freeAudio_review_test"
package = types.ModuleType(PACKAGE)
package.__path__ = [str(CODE)]
sys.modules[PACKAGE] = package
with patch.dict(sys.modules, {
    "globalVars": types.SimpleNamespace(appArgs=types.SimpleNamespace(configPath="unused")),
    PACKAGE + ".externalSources": types.ModuleType(PACKAGE + ".externalSources"),
}):
    manager_module = importlib.import_module(PACKAGE + ".stationManager")
    StationManager = manager_module.StationManager
sys.modules[PACKAGE + ".stationManager"] = manager_module
categories = importlib.import_module(PACKAGE + ".favoriteCategories")
profiles = importlib.import_module(PACKAGE + ".stationAudioProfiles")
graphic_config = importlib.import_module(PACKAGE + ".graphicEqConfig")
FavoriteCategories, station_key, ALL = categories.FavoriteCategories, categories.station_key, categories.ALL
SAVE_OPTIONS, BOOST_DEFAULTS = profiles.SAVE_OPTIONS, profiles.BOOST_DEFAULTS
defaults, resolve, capture, merge, apply = profiles.defaults, profiles.resolve, profiles.capture, profiles.merge, profiles.apply
GRAPHIC_EQ_KEYS = graphic_config.GRAPHIC_EQ_KEYS
FREQUENCIES = next(ast.literal_eval(n.value) for n in ast.walk(ast.parse((CODE / "graphicEqualizer.py").read_text(encoding="utf-8-sig")))
                   if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "FREQUENCIES" for t in n.targets))
ui = types.SimpleNamespace(message=Mock())

def methods(filename, names, ns=None):
    namespace = dict(ns or {})
    nodes = [n for n in ast.walk(ast.parse((CODE / filename).read_text(encoding="utf-8-sig")))
             if isinstance(n, ast.FunctionDef) and n.name in names]
    if len(nodes) != len(names):
        raise AssertionError("Missing production method")
    exec(compile(ast.Module(body=nodes, type_ignores=[]), filename, "exec"), namespace)
    return {name: namespace[name] for name in names}

def station(i, name=None):
    return {"stationuuid": str(i), "name": name or "Station " + str(i), "url": "https://example.invalid/" + str(i)}

common = types.SimpleNamespace(station=station, methods=methods, CODE=CODE)
class ModelTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.path=Path(self.tmp.name)/'favoriteCategories.json'
        self.favs=[station(i) for i in range(4)]
        self.store=FavoriteCategories(str(self.path), lambda:list(self.favs))
    def test_legacy_untouched_and_all(self):
        before=copy.deepcopy(self.favs)
        self.assertEqual(self.store.stations(),before)
        self.assertFalse(self.path.exists())
        cid=self.store.create('Dance');self.store.add(cid,[station_key(self.favs[0])])
        self.favs.append(station(5))
        self.assertEqual(len(self.store.stations(ALL)),5)
        self.assertEqual(len(self.store.stations(cid)),1)
        self.assertEqual(self.favs[:4],before)
    def test_multi_copy_deduplicate_multiple_categories(self):
        a=self.store.create('Dance');b=self.store.create('Rock')
        keys=[station_key(s) for s in self.favs[:3]]
        self.assertEqual(self.store.add(a,keys+keys),3)
        self.assertEqual(self.store.add(a,keys),0)
        self.assertEqual(self.store.add(b,keys[:1]),1)
        self.assertEqual(len(self.store.stations(ALL)),4)
        self.assertEqual(self.store.remove(a,keys[:1]),1)
        self.assertEqual(len(self.store.stations(b)),1)
    def test_rename_delete_and_protected_all(self):
        cid=self.store.create('Dance');self.store.rename(cid,'90s')
        self.assertEqual(self.store.name(cid),'90s')
        self.store.select(cid);self.store.delete(cid)
        self.assertEqual(self.store.selected,ALL);self.assertEqual(len(self.favs),4)
        for action in (lambda:self.store.rename(ALL,'Other'),lambda:self.store.delete(ALL),lambda:self.store.create(' ALL '),lambda:self.store.create(' ')):
            with self.assertRaises(ValueError):action()
    def test_order_and_per_category_position_persist(self):
        a=self.store.create('A');b=self.store.create('B')
        for cid in (a,b):self.store.add(cid,[station_key(s) for s in self.favs])
        self.store.select(a);self.store.reorder(list(reversed(self.favs)));self.store.remember(self.favs[2])
        self.store.move_category(b,-1);self.store.select(b);self.store.remember(self.favs[1]);self.store.select(a)
        restored=FavoriteCategories(str(self.path),lambda:self.favs)
        self.assertEqual(restored.selected,a)
        self.assertEqual(restored.position(),station_key(self.favs[2]))
        self.assertEqual(restored.stations(a),list(reversed(self.favs)))
        self.assertEqual(restored.stations(b),self.favs)
        self.assertEqual(restored.categories()[1][0],b)
        restored.select(b);self.assertEqual(restored.position(),station_key(self.favs[1]))
    def test_delete_and_rename_station(self):
        a=self.store.create('Dance');self.store.add(a,[station_key(s) for s in self.favs])
        self.favs[0]['name']='Renamed'
        self.assertEqual(self.store.stations(a)[0]['name'],'Renamed')
        self.favs.pop(1);self.store.reconcile()
        self.assertEqual(self.store.stations(a),self.favs)
        self.assertNotIn('uuid:1',self.path.read_text())
    def test_fallback_reference(self):
        self.favs=[{'name':'Legacy','url':'https://example.invalid/old'}]
        a=self.store.create('Old');key=station_key(self.favs[0]);self.store.add(a,[key])
        self.favs[0]['name']='New name'
        self.assertEqual(self.store.stations(a),self.favs)
        self.assertTrue(key.startswith('url:'))
    def test_corruption_preserved(self):
        for bad in ('{bad','[]','{"version":9}','{"version":1,"categories":true}'):
            self.path.write_text(bad)
            store=FavoriteCategories(str(self.path),lambda:self.favs)
            self.assertTrue(store.load_error);self.assertEqual(store.selected,ALL)
            self.assertEqual(store.stations(),self.favs)
            store.create('Recovered')
            backups=list(self.path.parent.glob('*.bak'))
            self.assertTrue(any(p.read_text()==bad for p in backups))
    def test_failed_write_transaction(self):
        a=self.store.create('A');before=self.path.read_bytes();data=copy.deepcopy(self.store.data)
        with patch('os.replace',side_effect=OSError('blocked')):
            with self.assertRaises(OSError):self.store.rename(a,'B')
        self.assertEqual(self.path.read_bytes(),before);self.assertEqual(self.store.data,data)
    def test_deleted_by_older_version_is_pruned_before_readd(self):
        a=self.store.create('A');self.store.add(a,[station_key(self.favs[0])])
        removed=self.favs.pop(0)
        restored=FavoriteCategories(str(self.path),lambda:self.favs)
        self.favs.append(removed)
        self.assertEqual(restored.stations(a),[])
    def test_missing_station_keys_cannot_create_membership(self):
        a=self.store.create('A')
        self.assertEqual(self.store.add(a,[None,'uuid:missing']),0)
    def test_original_manager_add_remove_import(self):
        manager=StationManager.__new__(StationManager);manager._favorites=copy.deepcopy(self.favs)
        manager.favorite_categories=FavoriteCategories(str(self.path),manager.get_favorites)
        legacy=Path(self.tmp.name)/'freeAudio_favorites.json'
        with patch('freeAudio_review_test.stationManager._get_favorites_path',return_value=str(legacy)):
            a=manager.favorite_categories.create('A')
            manager.favorite_categories.add(a,[station_key(s) for s in self.favs])
            manager.add_favorite(station(8))
            self.assertEqual(len(manager.get_favorites()),5)
            self.assertEqual(len(manager.favorite_categories.stations(a)),4)
            manager.remove_favorite(self.favs[0])
            self.assertNotIn(self.favs[0],manager.favorite_categories.stations(a))
            saved=json.loads(legacy.read_text());self.assertIsInstance(saved,list)
            source=Path(self.tmp.name)/'import.json';source.write_text(json.dumps([station(11)]))
            manager.import_favorites(str(source),merge=False)
            self.assertEqual(manager.favorite_categories.stations(a),[])
            self.assertEqual(len(manager.get_favorites()),1)


def section():
    result={'volume':50,'audio_fx':'echo','graphic_eq_enabled':False}
    result.update({k:i-4 for i,k in enumerate(GRAPHIC_EQ_KEYS)})
    result.update({'eq_gain_'+k:v for k,v in BOOST_DEFAULTS.items()})
    return result


class Player:
    def __init__(self):
        self.volume=50;self.fx='echo';self.boost=dict(BOOST_DEFAULTS)
        self._graphic_eq=(False,tuple(i-4 for i in range(11)))
        self.calls=[]
    def get_volume(self):return self.volume
    def get_fx(self):return self.fx
    def get_eq_gain(self,k):return self.boost[k]
    def set_volume(self,v):self.calls.append(('volume',v));self.volume=v
    def set_fx(self,v):self.calls.append(('fx',v));self.fx=v
    def set_eq_gain(self,k,v):self.calls.append(('boost',k,v));self.boost[k]=v
    def set_graphic_eq(self,enabled,gains):self.calls.append(('graphic',enabled,tuple(gains)));self._graphic_eq=(enabled,tuple(gains))
    def get_playback_rate(self):return 1.25
    def get_transpose(self):return -2
    def has_media(self):return True


class DataTests(unittest.TestCase):
    def setUp(self):self.section=section();self.player=Player()
    def test_exact_six_labels_and_fields(self):
        self.assertEqual([s for s,f in SAVE_OPTIONS],['Volume only','Effects only','Volume and effects','Equalizer only','Volume and equalizer','Volume, equalizer and effects'])
        state=capture(self.player,self.section)
        expected=[{'volume'},{'fx','eq_gains'},{'volume','fx','eq_gains'},{'graphic_eq'},{'volume','graphic_eq'},{'volume','graphic_eq','fx','eq_gains'}]
        for (_,fields),keys in zip(SAVE_OPTIONS,expected):self.assertEqual(set(merge(None,fields,state)),keys)
    def test_get_only_nvda_configuration_contract(self):
        class Section:
            def get(inner, key, default=None): return self.section.get(key, default)
            def __iter__(inner): raise AssertionError("Do not iterate the NVDA section")
        section_proxy = Section()
        self.assertEqual(resolve({"volume": 23}, section_proxy), resolve({"volume": 23}, self.section))
        tree = ast.parse((CODE / "playbackCoreMixin.py").read_text(encoding="utf-8-sig"))
        assignment = next(n for n in ast.walk(tree) if isinstance(n, ast.Assign)
                          and any(isinstance(t, ast.Name) and t.id == "profile_state" for t in n.targets))
        namespace = {"resolve": resolve, "station_audio": {"volume": 23},
                     "config": types.SimpleNamespace(conf={"freeAudio": section_proxy})}
        exec(compile(ast.Module(body=[assignment], type_ignores=[]), "snapshot", "exec"), namespace)
        self.assertEqual(namespace["profile_state"]["volume"], 23)
    def test_every_save_option_merges_unselected_groups(self):
        old={'volume':3,'fx':'weird','eq_gains':{'eq_bass':4},'graphic_eq':{'enabled':True,'gains':[11]*10},'future':{'x':[1]},'speed':1.5}
        before=copy.deepcopy(old);state=capture(self.player,self.section)
        for label,fields in SAVE_OPTIONS:
            merged=merge(old,fields,state)
            for group,keys in [('volume',('volume',)),('effects',('fx','eq_gains')),('equalizer',('graphic_eq',))]:
                for key in keys:self.assertEqual(merged[key],state[key] if group in fields else old[key],label)
            self.assertEqual(merged['future'],old['future']);self.assertEqual(merged['speed'],1.5)
            merged['future']['x'].append(9)
        self.assertEqual(old,before)
    def test_equalizer_enabled_disabled_and_all_eleven_bands(self):
        for enabled in (False,True):
            self.player._graphic_eq=(enabled,tuple(range(-10,1)))
            profile=merge(None,{'equalizer'},capture(self.player,self.section))
            target=resolve(profile,self.section)
            self.assertEqual(target['graphic_eq'],{'enabled':enabled,'gains':list(range(-10,1))})
            self.assertEqual(target['fx'],'echo')
        self.assertEqual(GRAPHIC_EQ_KEYS[-2:],('graphic_eq_9','graphic_eq_8'))
        self.assertEqual(FREQUENCIES,(32,64,125,250,500,1000,2000,4000,8000,12000,16000))
    def test_legacy_ten_band_profile_preserves_positions_and_input(self):
        gains=list(range(-5,5))
        profile={'graphic_eq':{'enabled':True,'gains':gains}}
        before=copy.deepcopy(profile)
        state=resolve(profile,self.section)
        self.assertEqual(state['graphic_eq']['gains'],[0]+gains)
        self.assertEqual(profile,before)
    def test_legacy_nine_band_profile_adds_flat_new_bands(self):
        gains=list(range(9))
        state=resolve({'graphic_eq':{'enabled':True,'gains':gains}},self.section)
        self.assertEqual(state['graphic_eq']['gains'],[0]+gains[:8]+[0]+gains[8:])
    def test_32_hz_has_new_key_without_reassigning_existing_keys(self):
        self.assertEqual(GRAPHIC_EQ_KEYS,tuple('graphic_eq_%d'%i for i in (10,0,1,2,3,4,5,6,7,9,8)))
        self.assertEqual(graphic_config.get_graphic_eq_gains({'graphic_eq_0':7}),[0,7]+[0]*9)
    def test_switch_between_overrides_and_global_fallback(self):
        baseline=copy.deepcopy(self.section)
        a={'volume':90,'fx':'weird,eq_bass','eq_gains':{'eq_bass':13},'graphic_eq':{'enabled':True,'gains':[8]*10}}
        b={'volume':20}
        for profile in (a,b,None,a,{'graphic_eq':{'enabled':False,'gains':[-7]*10}}):
            target=resolve(profile,self.section);apply(self.player,target)
            self.assertEqual(capture(self.player,self.section),target)
        self.assertEqual(self.section,baseline)
        apply(self.player,resolve(b,self.section))
        self.assertEqual(self.player.fx,'echo');self.assertEqual(self.player.boost,BOOST_DEFAULTS)
        self.assertEqual(self.player._graphic_eq,(False,tuple(i-4 for i in range(11))))
    def test_legacy_profiles_keep_fx_and_boost_params(self):
        legacy={'volume':77,'fx':'weird,eq_bass,eq_treble','eq_gains':{'eq_bass':12,'eq_treble':-3,'eq_vocal':2}}
        before=copy.deepcopy(legacy)
        state=resolve(legacy,self.section)
        self.assertEqual(state['fx'],legacy['fx']);self.assertEqual(state['eq_gains'],legacy['eq_gains'])
        self.assertEqual(state['graphic_eq'],defaults(self.section)['graphic_eq'])
        updated=merge(legacy,{'volume'},dict(state,volume=55))
        self.assertEqual(updated['eq_gains'],legacy['eq_gains'])
        self.assertEqual(legacy,before)
    def test_corrupt_partial_profile_safe_fallback(self):
        base=defaults(self.section)
        for bad in (None,[],{'volume':'broken','fx':None,'graphic_eq':{'enabled':True,'gains':[8]}}, {'volume':float('nan'),'graphic_eq':False}):
            self.assertEqual(resolve(bad,self.section),base)
        self.assertEqual(resolve({'eq_gains':{'eq_bass':2}},self.section)['eq_gains'],dict(BOOST_DEFAULTS,eq_bass=2))
    def test_unchanged_state_does_not_rebuild_effects(self):
        apply(self.player,resolve(None,self.section));self.assertEqual(self.player.calls,[])
        apply(self.player,resolve({'volume':80},self.section));self.assertEqual(self.player.calls,[('volume',80)])
    def test_restart_and_category_references_share_single_profile(self):
        from freeAudio_review_test.favoriteCategories import FavoriteCategories,station_key
        with tempfile.TemporaryDirectory() as tmp:
            station=common.station(1);favs=[station]
            cats=FavoriteCategories(str(Path(tmp)/'categories.json'),lambda:favs)
            a=cats.create('Dance');b=cats.create('Rock')
            for cid in (a,b):cats.add(cid,[station_key(station)])
            station['station_audio']=merge(None,{'equalizer'},capture(self.player,self.section))
            self.assertIs(cats.stations(a)[0],cats.stations(b)[0])
            persisted=json.dumps(favs);reloaded=json.loads(persisted)
            cats2=FavoriteCategories(str(Path(tmp)/'categories.json'),lambda:reloaded)
            self.assertEqual(resolve(cats2.stations(a)[0]['station_audio'],self.section),resolve(station['station_audio'],self.section))
            self.assertEqual(len(reloaded),1)
    def test_production_save_from_category_persists_station_profile(self):
        from freeAudio_review_test.stationManager import StationManager
        from freeAudio_review_test.favoriteCategories import FavoriteCategories,station_key
        save=common.methods('radioDialog.py',('_on_save_audio_profile',),{'ui':ui,'_':lambda s:s})['_on_save_audio_profile']
        with tempfile.TemporaryDirectory() as tmp:
            manager=StationManager.__new__(StationManager);manager._favorites=[common.station(1)]
            manager.favorite_categories=FavoriteCategories(str(Path(tmp)/'categories.json'),manager.get_favorites)
            cid=manager.favorite_categories.create('Dance');manager.favorite_categories.add(cid,[station_key(manager._favorites[0])])
            station=manager.favorite_categories.stations(cid)[0]
            profile=merge({'fx':'weird','eq_gains':{'eq_bass':12}}, {'equalizer'}, capture(self.player,self.section))
            owner=types.SimpleNamespace(_get_selected_station=lambda:(station,0),_manager=manager,
                _prompt_and_build_audio_profile=lambda *a,**k:profile)
            path=Path(tmp)/'favorites.json'
            with patch('freeAudio_review_test.stationManager._get_favorites_path',return_value=str(path)):
                save(owner,None)
                restored=StationManager.__new__(StationManager);restored._favorites=[];restored._load_favorites()
            self.assertEqual(restored.get_favorites()[0]['station_audio'],profile)
            self.assertEqual(len(restored.get_favorites()),1)


class WorkerIntegrationTests(unittest.TestCase):
    def test_rapid_switch_is_serialized_and_final_station_wins(self):
        tree=ast.parse((CODE/'playbackCoreMixin.py').read_text(encoding='utf-8-sig'))
        worker=next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='_apply_profile_and_play')
        started=threading.Event();release=threading.Event()
        class BlockingPlayer(Player):
            def set_volume(self,value):
                if value==80:
                    started.set()
                    if not release.wait(2):raise AssertionError('test release timeout')
                super().set_volume(value)
        player=BlockingPlayer();plugin=types.SimpleNamespace(_play_token=1,_station_profile_lock=threading.Lock(),_player=player,
            _sync_station_audio=Mock(),_start_playing=Mock(),_pending_station=None)
        def build(token,profile):
            ns={'self':plugin,'token':token,'profile_state':resolve(profile,section()),'apply_station_audio':apply,
                'wx':types.SimpleNamespace(CallAfter=lambda *a,**k:None),'is_podcast_like':False,
                'url':str(token),'name':str(token),'url_resolved':'','station':common.station(token),'announce':False}
            exec(compile(ast.Module(body=[worker],type_ignores=[]),'worker','exec'),ns)
            return ns['_apply_profile_and_play']
        old=threading.Thread(target=build(1,{'volume':80,'fx':'weird','graphic_eq':{'enabled':True,'gains':[9]*10}}))
        newprofile={'volume':30,'graphic_eq':{'enabled':False,'gains':[-5]*10}}
        old.start();self.assertTrue(started.wait(2));plugin._play_token=2
        new=threading.Thread(target=build(2,newprofile));new.start();release.set()
        old.join(2);new.join(2)
        self.assertFalse(old.is_alive());self.assertFalse(new.is_alive())
        self.assertEqual(capture(player,section()),resolve(newprofile,section()))
        plugin._start_playing.assert_called_once()
        self.assertEqual(plugin._start_playing.call_args.args[0],'2')
    def test_production_worker_restores_resolved_groups_and_drops_stale_token(self):
        # Execute the actual nested worker body, including lock/token checks,
        # rather than a duplicate of the production apply orchestration.
        tree=ast.parse((CODE/'playbackCoreMixin.py').read_text(encoding='utf-8-sig'))
        worker=next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name=='_apply_profile_and_play')
        player=Player();events=[];plugin=types.SimpleNamespace(_play_token=1,_station_profile_lock=threading.Lock(),_player=player,
            _sync_station_audio=Mock(),_start_playing=Mock(),_pending_station={'name':'A'})
        target=resolve({'graphic_eq':{'enabled':True,'gains':[5]*10}},section())
        ns={'self':plugin,'token':1,'profile_state':target,'apply_station_audio':apply,
            'wx':types.SimpleNamespace(CallAfter=lambda f,*args,**kwargs:events.append((f,args,kwargs))),
            'is_podcast_like':False,'url':'https://example.invalid/1','name':'A','url_resolved':'',
            'station':common.station(1),'announce':False}
        exec(compile(ast.Module(body=[worker],type_ignores=[]),'worker','exec'),ns)
        ns['_apply_profile_and_play']()
        self.assertEqual(player._graphic_eq,(True,(0,)+(5,)*10));plugin._start_playing.assert_called_once()
        plugin._play_token=2;player.calls.clear();ns['_apply_profile_and_play']()
        self.assertEqual(player.calls,[]);self.assertEqual(plugin._start_playing.call_count,1)



_queue = []
wx = types.SimpleNamespace(CallAfter=lambda f, *a, **k: _queue.append(lambda: f(*a, **k)))
def drain():
    while _queue: _queue.pop(0)()
app = types.SimpleNamespace(Yield=drain)
def script(**kwargs): return lambda f: f
NAV = methods("playbackCoreMixin.py", ("_switch_favorite_category", "script_nextStation", "script_prevStation",
    "script_previousFavoriteCategory", "script_nextFavoriteCategory"),
    {"wx": wx, "ui": ui, "script": script, "_": lambda s: s, "log": Mock(),
     "station_key": station_key, "__package__": PACKAGE})
class NavigationTests(ModelTests):
    def setUp(self):
        super().setUp()
        self.a=self.store.create('Dance');self.empty=self.store.create('Empty')
        self.store.add(self.a,[station_key(self.favs[3]),station_key(self.favs[1])])
        self.p=types.SimpleNamespace(_manager=types.SimpleNamespace(favorite_categories=self.store,get_category_favorites=self.store.stations),
            _dialog=None,_player=types.SimpleNamespace(has_media=lambda:True),_play_station=Mock(),
            _nav_current_station=lambda:self.current,_pending_station=None)
        self.current=None
        for name,f in NAV.items():setattr(self.p,name,types.MethodType(f,self.p))
        ui.message.reset_mock()
    def test_outside_first_empty_wrap_no_extra_speech(self):
        self.p._switch_favorite_category(1)
        self.assertEqual(ui.message.call_args.args,('Dance',))
        self.p._play_station.assert_called_once_with(self.favs[3],announce=False)
        self.p._switch_favorite_category(1)
        self.assertEqual(ui.message.call_args.args,('Empty',));self.assertEqual(self.p._play_station.call_count,1)
        self.p._switch_favorite_category(1)
        self.assertEqual(self.store.selected,ALL)
        self.assertEqual(self.p._play_station.call_args.args[0],self.favs[0])
    def test_next_previous_within_category(self):
        self.store.select(self.a);self.current=self.favs[3]
        self.p.script_nextStation(Mock());self.assertEqual(self.p._play_station.call_args.args[0],self.favs[1])
        self.current=self.favs[1];self.p.script_prevStation(Mock())
        self.assertEqual(self.p._play_station.call_args.args[0],self.favs[3])
    def test_inside_does_not_play_and_announces_name_only(self):
        dialog=Mock();dialog.IsShown.return_value=True;dialog.IsActive.return_value=True;dialog._notebook.GetSelection.return_value=1
        def switch(direction):self.store.select(self.a);return True
        dialog.switch_favorite_category.side_effect=switch;self.p._dialog=dialog
        self.p._switch_favorite_category(1)
        self.p._play_station.assert_not_called();ui.message.assert_called_once_with('Dance')
    def test_empty_custom_category_does_not_send_desktop_shortcuts(self):
        self.store.select(self.empty)
        gesture=Mock()
        self.p.script_nextStation(gesture);self.p.script_prevStation(gesture)
        gesture.send.assert_not_called();self.p._play_station.assert_not_called()
    def test_restore_does_not_start_playback(self):
        self.store.select(self.a)
        restored=FavoriteCategories(str(self.path),lambda:self.favs)
        self.assertEqual(restored.selected,self.a);self.p._play_station.assert_not_called()
    def test_queued_shortcuts_keep_order(self):
        self.p.script_nextFavoriteCategory(None)
        self.p.script_nextFavoriteCategory(None)
        app.Yield()
        self.assertEqual(self.store.selected,self.empty)
        self.assertEqual([c.args[0] for c in ui.message.call_args_list],['Dance','Empty'])
        self.p._play_station.assert_called_once_with(self.favs[3],announce=False)


for name in ModelTests.__dict__:
    if name.startswith("test_") and name not in NavigationTests.__dict__:
        setattr(NavigationTests, name, None)

class EqualizerSpeechTests(unittest.TestCase):
    def setUp(self):
        class Slider:
            def __init__(self,value=0):self.value=value;self.writes=[]
            def GetValue(self):return self.value
            def SetValue(self,value):self.value=value;self.writes.append(value)
        self.sliders=[Slider() for i in range(11)]
        self.toggle=Slider(True)
        self.section={"graphic_eq_enabled":True}
        self.messages=Mock()
        functions=methods("graphicEqualizer.py",("on_gain","sync_from_player","GetValue"),
            {"config":types.SimpleNamespace(conf={"freeAudio":self.section}),
             "normalize_graphic_eq_gains":graphic_config.normalize_graphic_eq_gains, "GRAPHIC_EQ_KEYS":GRAPHIC_EQ_KEYS,"ui":types.SimpleNamespace(message=self.messages),
             "wx":types.SimpleNamespace(ACC_OK=0,ACC_NOT_IMPLEMENTED=1),"_":lambda s:s})
        self.functions=functions
        self.player=types.SimpleNamespace(_graphic_eq=(True,(0,)*11))
        self.panel=types.SimpleNamespace(sliders=self.sliders,toggle=self.toggle,player=self.player)
        def apply_current():
            self.player._graphic_eq=(True,tuple(self.section.get(key,0) for key in GRAPHIC_EQ_KEYS))
            functions["sync_from_player"](self.panel)
        self.panel.apply=apply_current
    def test_arrow_update_has_no_second_announcement_or_redundant_setters(self):
        for band in range(11):
            self.sliders[band].value=-2
            self.functions["on_gain"](self.panel,None,band)
            self.assertEqual(self.player._graphic_eq[1][band],-2)
        self.messages.assert_not_called()
        self.assertTrue(all(not slider.writes for slider in self.sliders))
        self.assertFalse(self.toggle.writes)
    def test_native_accessible_value_still_exposes_signed_db(self):
        accessible=types.SimpleNamespace(GetWindow=lambda:self.sliders[0])
        for value in (-20,-2,0,2,20):
            self.sliders[0].value=value
            self.assertEqual(self.functions["GetValue"](accessible,0),(0,"%+d dB"%value))
    def test_profile_sync_updates_only_different_controls(self):
        self.player._graphic_eq=(False,(3,)+(0,)*10)
        self.functions["sync_from_player"](self.panel)
        self.assertEqual(self.toggle.writes,[False])
        self.assertEqual(self.sliders[0].writes,[3])
        self.assertTrue(all(not slider.writes for slider in self.sliders[1:]))
        self.messages.assert_not_called()


if __name__ == "__main__":
    unittest.main()
