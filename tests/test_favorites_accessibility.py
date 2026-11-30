"""Portable cursor/help-event regressions. Native wx and speech use test doubles.

For live NVDA/wx validation, see the separately recorded test report.
"""
import importlib
import inspect
from pathlib import Path
import sys
import types
import unittest
from unittest.mock import Mock, patch
import test_favorite_categories_and_profiles as common

_focus = [None]
class List:
    def __init__(self): self.rows=[]; self.selection=-1
    def GetSelection(self): return self.selection
    def GetCount(self): return len(self.rows)
    def SetSelection(self,i): self.selection=i
    def GetString(self,i): return self.rows[i]
    def SetString(self,i,s): self.rows[i]=s
    def FindString(self,s): return self.rows.index(s) if s in self.rows else -1
    def Clear(self): self.rows.clear();self.selection=-1
    def Append(self,s): self.rows.append(s)
    def SetFocus(self): _focus[0]=self
    def GetHandle(self): return id(self)
    def Bind(self,*a): pass
class Text:
    def __init__(self): self.text=""
    def GetValue(self): return self.text
    def ChangeValue(self,s): self.text=s
    def SetFocus(self): _focus[0]=self
class Button:
    def SetFocus(self): _focus[0]=self
    def SetDefault(self): pass

wx=types.SimpleNamespace(Window=types.SimpleNamespace(FindFocus=lambda:_focus[0]),
    MOD_NONE=0,MOD_SHIFT=1,NOT_FOUND=-1,EVT_SET_FOCUS=object(),
    YES_NO=1,NO_DEFAULT=2,ICON_QUESTION=4,ID_YES=1,ID_NO=0,
    MessageDialog=Mock(),MessageBox=Mock(),OK=8,ICON_ERROR=16)
for key in ("UP","PAGEUP","PAGEDOWN","SPACE","RIGHT","LEFT","DELETE"):
    setattr(wx,"WXK_"+key,key)
ui=types.SimpleNamespace(message=Mock())
package=types.ModuleType("freeAudio_accessibility_test");package.__path__=[str(common.CODE)]
sys.modules[package.__name__]=package
def init_translation():
    frame=inspect.currentframe().f_back
    frame.f_globals["_"]=lambda s:s
    frame.f_globals["ngettext"]=lambda s,p,n:s if n==1 else p
with patch.dict(sys.modules, {"wx":wx,"ui":ui,"addonHandler":types.SimpleNamespace(initTranslation=init_translation)}):
    category_ui=importlib.import_module(package.__name__+".favoriteCategoryUI")
    announcements=importlib.import_module(package.__name__+".categoryAnnouncements")
sys.modules[package.__name__+".favoriteCategoryUI"]=category_ui
sys.modules[package.__name__+".categoryAnnouncements"]=announcements
quiet_refresh,end_quiet=announcements.quiet_refresh,announcements.end_quiet
app=types.SimpleNamespace(Yield=lambda:None)

class Harness(category_ui.FavoriteCategoryUI):
    def __init__(self,manager):
        self._manager=manager
        self._notebook=types.SimpleNamespace(GetSelection=lambda:1)
        self._fav_list=List();self._fav_filter=Text();self._category_choice=List()
        self._play_btn=Button();self._fav_marked=set()
        self._category_pending_key=None;self._category_restore=False
        self._fav_pending_name="";self._moving_station_index=-1
        self._update_fav_button=Mock();self._update_save_audio_btn=Mock();self._update_category_choice=Mock()
        self._refresh_fav_list()
    def Show(self): pass
    def Destroy(self): pass
    def _fav_display_label(self,s,marked=False):return s["name"]
    def _get_selected_station(self):
        i=self._fav_list.GetSelection()
        return (self._fav_filtered[i],i) if 0<=i<len(self._fav_filtered) else (None,-1)

namespace={"wx":wx,"ui":ui,"ALL":common.ALL,"station_key":common.station_key,
    "_":lambda s:s,"_matches_favorites_query":lambda s,q:q.lower() in s["name"].lower()}
for name,f in common.methods("radioDialog.py",("_refresh_fav_list","_refresh_fav_list_no_select",
    "_on_fav_list_focus","_on_fav_list_key"),namespace).items():
    setattr(Harness,name,f)

class AccessibilityTests(unittest.TestCase):
    def setUp(self):
        import tempfile
        from freeAudio_accessibility_test.favoriteCategories import FavoriteCategories
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.favs=[common.station(i) for i in range(30)]
        self.store=FavoriteCategories(str(Path(self.tmp.name)/'categories.json'),lambda:self.favs)
        self.manager=types.SimpleNamespace(get_favorites=lambda:self.favs,favorite_categories=self.store,
            get_category_favorites=self.store.stations,is_favorite=lambda s:s in self.favs)
        self.d=Harness(self.manager);self.d.Show();app.Yield();self.addCleanup(self.d.Destroy)
        self.d._fav_list.Bind(wx.EVT_SET_FOCUS,self.d._on_fav_list_focus)
        self.cid=self.store.create('Dance')
        self.store.add(self.cid,[common.station_key(s) for s in self.favs]);self.d._set_category(self.cid)
        self.d._fav_list.SetFocus();app.Yield()
        self.d._favorite_help_seen={self.cid};self.d._favorite_help_pending=False
        end_quiet();ui.message.reset_mock();ui.message.side_effect=None
        self.focus=None;self.normal=object()
        modules={'api':types.SimpleNamespace(getFocusObject=lambda:self.focus),
            'controlTypes':types.SimpleNamespace(Role=types.SimpleNamespace(LISTITEM='item',LIST='list')),
            'speech':types.SimpleNamespace(Spri=types.SimpleNamespace(NORMAL=self.normal))}
        patcher=patch.dict(sys.modules,modules);patcher.start();self.addCleanup(patcher.stop)
        hooks=common.methods('__init__.py',('_category_synthetic_event','event_gainFocus','event_selection'),
            {'__package__':'freeAudio_accessibility_test'})
        self.plugin=types.SimpleNamespace(_dialog=self.d)
        for name,f in hooks.items():setattr(self.plugin,name,types.MethodType(f,self.plugin))

    def remove(self,index,count=None,marks=(),confirm=True):
        if count is not None:
            self.store.remove(self.cid,[common.station_key(s) for s in self.favs[count:]])
            self.d._refresh_fav_list()
        self.d._fav_list.SetSelection(index);self.d._fav_marked=set(marks)
        class Confirmation:
            def __init__(self,*a,**k):pass
            def ShowModal(self):return wx.ID_YES if confirm else wx.ID_NO
            def Destroy(self):pass
        with patch('freeAudio_accessibility_test.favoriteCategoryUI.wx.MessageDialog',Confirmation):
            self.d._remove_category_stations()
        app.Yield()
        return self.d._get_selected_station()

    def test_remove_middle_selects_successor_at_same_position(self):
        selected,index=self.remove(17)
        self.assertEqual((selected['stationuuid'],index),('18',17))
        self.assertEqual(wx.Window.FindFocus(),self.d._fav_list)
        self.assertEqual(len(self.favs),30);self.assertEqual(len(self.store.stations(self.cid)),29)
        self.assertEqual(self.store.position(),common.station_key(selected))
    def test_remove_first_selects_next_first(self):
        selected,index=self.remove(0)
        self.assertEqual((selected['stationuuid'],index),('1',0))
        self.assertEqual(wx.Window.FindFocus(),self.d._fav_list)
    def test_remove_last_selects_previous(self):
        selected,index=self.remove(29)
        self.assertEqual((selected['stationuuid'],index),('28',28))
        self.assertEqual(wx.Window.FindFocus(),self.d._fav_list)
    def test_remove_only_station_uses_existing_all_empty_focus_behavior(self):
        selected,index=self.remove(0,count=1)
        self.assertIsNone(selected);self.assertEqual(self.d._fav_list.GetCount(),0)
        self.assertEqual(wx.Window.FindFocus(),self.d._play_btn)
    def test_cancel_preserves_cursor_membership_and_focus(self):
        selected,index=self.remove(17,confirm=False)
        self.assertEqual((selected['stationuuid'],index),('17',17))
        self.assertEqual(len(self.store.stations(self.cid)),30)
        self.assertEqual(wx.Window.FindFocus(),self.d._fav_list)
    def test_bulk_remove_retains_unremoved_current_station(self):
        marks=[common.station_key(self.favs[i]) for i in (2,3)]
        selected,index=self.remove(17,marks=marks)
        self.assertEqual((selected['stationuuid'],index),('17',15))
    def test_bulk_remove_current_selects_next_survivor(self):
        marks=[common.station_key(self.favs[i]) for i in (2,17,18)]
        selected,index=self.remove(17,marks=marks)
        self.assertEqual((selected['stationuuid'],index),('19',16))
    def test_filtered_removal_keeps_visible_successor(self):
        self.d._fav_filter.ChangeValue('Station 1');self.d._refresh_fav_list()
        i=next(i for i,s in enumerate(self.d._fav_filtered) if s['stationuuid']=='17')
        selected,index=self.remove(i)
        self.assertEqual((selected['stationuuid'],index),('18',i))
        self.assertEqual(wx.Window.FindFocus(),self.d._fav_list)
    def station_event(self,role='item'):
        obj=types.SimpleNamespace(windowHandle=self.d._fav_list.GetHandle(),role=role)
        self.focus=obj
        return obj
    def focus_entry(self,cid):
        self.d._set_category(cid)
        self.d._fav_list.SetFocus();app.Yield()
        self.d._on_fav_list_focus(types.SimpleNamespace(Skip=lambda:None))
    def test_all_station_speech_precedes_help_without_paste_command(self):
        self.d._favorite_help_seen=set();self.focus_entry(common.ALL)
        ui.message.reset_mock();calls=[];ui.message.side_effect=lambda text,**k:calls.append(text)
        self.plugin.event_gainFocus(self.station_event(),lambda:calls.append('native list and station'))
        self.assertEqual(calls[0],'native list and station')
        self.assertEqual(len(calls),2);self.assertIn('Control+C copies',calls[1])
        self.assertNotIn('Control+V',calls[1]);self.assertIs(ui.message.call_args.kwargs['speechPriority'],self.normal)
    def test_custom_station_speech_precedes_help(self):
        self.d._favorite_help_seen=set();self.focus_entry(self.cid)
        ui.message.reset_mock();calls=[];ui.message.side_effect=lambda text,**k:calls.append(text)
        self.plugin.event_gainFocus(self.station_event(),lambda:calls.append('native station'))
        self.assertEqual(calls[0],'native station');self.assertIn('Control+V adds',calls[1]);self.assertEqual(len(calls),2)
    def test_no_help_from_wx_focus_itself(self):
        self.d._favorite_help_seen=set();ui.message.reset_mock()
        self.d._on_fav_list_focus(types.SimpleNamespace(Skip=lambda:None))
        ui.message.assert_not_called();self.assertTrue(self.d._favorite_help_pending)
    def test_list_parent_event_waits_for_selected_station_event(self):
        self.d._favorite_help_seen=set();self.focus_entry(self.cid);ui.message.reset_mock()
        self.plugin.event_gainFocus(self.station_event('list'),lambda:None)
        ui.message.assert_not_called()
        self.plugin.event_gainFocus(self.station_event(),lambda:None)
        ui.message.assert_called_once()
    def test_no_duplicate_help_on_arrows_refresh_or_return_to_same_category(self):
        self.d._favorite_help_seen=set();self.focus_entry(self.cid);ui.message.reset_mock()
        self.plugin.event_gainFocus(self.station_event(),lambda:None)
        self.assertEqual(ui.message.call_count,1)
        self.plugin.event_selection(self.station_event(),lambda:None)
        self.d._fav_list.SetSelection(4);self.d._refresh_fav_list()
        self.plugin.event_gainFocus(self.station_event(),lambda:None)
        self.d._on_fav_list_focus(types.SimpleNamespace(Skip=lambda:None))
        self.plugin.event_gainFocus(self.station_event(),lambda:None)
        self.assertEqual(ui.message.call_count,1)
    def key(self,selection,modifiers=wx.MOD_NONE,count=None):
        if count==0:
            self.store.remove(self.cid,[common.station_key(s) for s in self.favs]);self.d._refresh_fav_list()
        elif selection>=0:self.d._fav_list.SetSelection(selection)
        event=types.SimpleNamespace(GetKeyCode=lambda:wx.WXK_UP,GetModifiers=lambda:modifiers,Skip=Mock())
        self.d._on_fav_list_key(event)
        return event
    def test_up_on_first_repeats_help_in_all_and_custom_without_moving(self):
        for cid in (common.ALL,self.cid):
            self.d._set_category(cid);ui.message.reset_mock()
            event=self.key(0)
            self.assertEqual(self.d._fav_list.GetSelection(),0)
            event.Skip.assert_not_called();ui.message.assert_called_once()
    def test_up_on_other_items_passes_to_native_navigation(self):
        event=self.key(8)
        event.Skip.assert_called_once();ui.message.assert_not_called()
        self.assertEqual(self.d._fav_list.GetSelection(),8)
    def test_modified_up_and_empty_list_preserve_native_behavior(self):
        event=self.key(0,wx.MOD_SHIFT);event.Skip.assert_called_once();ui.message.assert_not_called()
        event=self.key(-1,count=0);event.Skip.assert_called_once();ui.message.assert_not_called()
    def test_queued_old_category_help_does_not_leak_to_new_category(self):
        self.d._favorite_help_seen=set();self.focus_entry(self.cid)
        self.d._set_category(common.ALL);end_quiet();ui.message.reset_mock()
        self.plugin.event_gainFocus(self.station_event(),lambda:None)
        ui.message.assert_not_called()
    def test_synthetic_refresh_and_wrong_focus_do_not_speak_help(self):
        self.d._favorite_help_seen=set();self.focus_entry(self.cid)
        obj=self.station_event();quiet_refresh(self.d);next_handler=Mock();ui.message.reset_mock()
        self.plugin.event_gainFocus(obj,next_handler)
        next_handler.assert_not_called();ui.message.assert_not_called()
        end_quiet();self.d._fav_filter.SetFocus();app.Yield()
        self.plugin.event_gainFocus(obj,lambda:None);ui.message.assert_not_called()
    def test_removal_does_not_repeat_already_heard_help(self):
        self.remove(17)
        self.plugin.event_gainFocus(self.station_event(),lambda:None)
        self.assertFalse(any('Period selects' in call.args[0] for call in ui.message.call_args_list))


if __name__ == "__main__":
    unittest.main()
