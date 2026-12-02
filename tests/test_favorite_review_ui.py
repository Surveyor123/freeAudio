"""Targeted PR #54 review regressions; no NVDA, audio or user configuration."""
import importlib
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import Mock, patch
import test_favorite_categories_and_profiles as common

class List:
    def __init__(self): self.items=[]; self.selection=-1; self.hook=lambda:None
    def GetItems(self): return self.items
    def SetItems(self,items): self.items=list(items)
    def GetSelection(self): return self.selection
    def SetSelection(self,index): self.selection=index; self.hook()
    def GetCount(self): return len(self.items)
    def GetHandle(self): return id(self)
    def SetString(self,index,value): self.items[index]=value; self.hook()
    def SetFocus(self): focus[0]=self
    def PopupMenu(self,menu): self.menu=menu
class Item:
    def __init__(self,label): self.label=label; self.enabled=True; self.action=None
    def Enable(self,value): self.enabled=value
class Menu:
    def __init__(self): self.items=[]; self.destroyed=False
    def Append(self,ident,label): item=Item(label); self.items.append(item); return item
    def AppendSeparator(self): pass
    def Bind(self,event,action,item): item.action=action
    def Destroy(self): self.destroyed=True
focus=[None]
wx=types.SimpleNamespace(Window=types.SimpleNamespace(FindFocus=lambda:focus[0]),
    Menu=Menu,ID_ANY=-1,NOT_FOUND=-1,EVT_MENU=object(),MOD_NONE=0,
    WXK_ESCAPE=27,WXK_WINDOWS_MENU=300,WXK_F10=310,WXK_TAB=9,
    YES_NO=1,NO_DEFAULT=2,ICON_QUESTION=4,ID_YES=1,OK=8,ICON_ERROR=16,MessageBox=Mock())
ui=types.SimpleNamespace(message=Mock())
name='favorite_review_ui'
package=types.ModuleType(name); package.__path__=[str(common.CODE)];sys.modules[name]=package
def init_translation():
    sys._getframe(1).f_globals['_']=lambda s:s
with patch.dict(sys.modules,{'wx':wx,'ui':ui,'addonHandler':types.SimpleNamespace(initTranslation=init_translation)}):
    module=importlib.import_module(name+'.favoriteCategoryUI')
announcements=importlib.import_module(name+'.categoryAnnouncements')
model=importlib.import_module(name+'.favoriteCategories')
def key(code,ctrl=False,shift=False,alt=False):
    return types.SimpleNamespace(GetKeyCode=lambda:code,GetModifiers=lambda:int(ctrl or shift or alt),
        ControlDown=lambda:ctrl,ShiftDown=lambda:shift,AltDown=lambda:alt)
class Harness(module.FavoriteCategoryUI):
    def __init__(self,store):
        self._manager=types.SimpleNamespace(favorite_categories=store)
        self._notebook=types.SimpleNamespace(GetSelection=lambda:1)
        self._category_choice=List();self._fav_list=List();self._fav_marked=set()
        self._category_clipboard=[];self._category_restore=False;self._category_pending_key=None
        self._moving_category_id=None;self._moving_station_index=-1
        self._fav_filter=types.SimpleNamespace(ChangeValue=lambda text:None)
        self._update_fav_button=Mock();self._update_save_audio_btn=Mock()
        self._refresh_fav_list();self._update_category_choice()
    def _refresh_fav_list(self):
        self._fav_filtered=self._categories.stations()
        self._fav_list.items=[s['name'] for s in self._fav_filtered]
        saved=self._categories.position()
        self._fav_list.selection=next((i for i,s in enumerate(self._fav_filtered) if model.station_key(s)==saved),0 if self._fav_filtered else -1)
    _refresh_fav_list_no_select=_refresh_fav_list
    def _get_selected_station(self):
        i=self._fav_list.GetSelection()
        return (self._fav_filtered[i],i) if 0<=i<len(self._fav_filtered) else (None,-1)
    def _fav_display_label(self,station,marked=False): return station['name']+(' (marked)' if marked else '')

class ReviewUITests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.stations=[common.station(i) for i in range(3)]
        self.file=Path(self.tmp.name)/'categories.json'
        self.store=model.FavoriteCategories(str(self.file),lambda:self.stations)
        self.a=self.store.create('A');self.b=self.store.create('B');self.c=self.store.create('C')
        self.store.add(self.a,[model.station_key(s) for s in self.stations])
        self.d=Harness(self.store);self.d._set_category(self.a)
        self.d._category_choice.SetFocus();ui.message.reset_mock();announcements.end_quiet()
        self.addCleanup(announcements.end_quiet)
    def test_comma_pick_arrows_drop_preserves_category_cursor_and_members(self):
        self.d._fav_list.SetSelection(1);self.d._save_category_position()
        before=self.store.stations(self.a)
        self.assertTrue(self.d._category_key(key(ord(','))))
        self.d._category_choice.SetSelection(3);self.d._on_category_choice(None)
        self.assertEqual(self.store.selected,self.a)
        self.assertEqual(self.store.stations(),before)
        self.d._category_key(key(ord(',')))
        self.assertEqual([cid for cid,_ in self.store.categories()],[model.ALL,self.b,self.c,self.a])
        restored=model.FavoriteCategories(str(self.file),lambda:self.stations)
        self.assertEqual(restored.position(),model.station_key(self.stations[1]))
        self.assertEqual(restored.selected,self.a);self.assertEqual(restored.stations(),before)
        self.assertIs(focus[0],self.d._category_choice)
    def test_adjacent_drop_and_upward_drop(self):
        self.assertTrue(self.store.move_category_to(self.a,self.b))
        self.assertEqual([cid for cid,_ in self.store.categories()],[model.ALL,self.b,self.a,self.c])
        self.assertTrue(self.store.move_category_to(self.c,self.b))
        self.assertEqual([cid for cid,_ in self.store.categories()],[model.ALL,self.c,self.b,self.a])
    def test_all_cannot_be_source_or_target(self):
        before=self.file.read_bytes()
        for source,target in ((model.ALL,self.a),(self.a,model.ALL)):
            with self.assertRaises(ValueError): self.store.move_category_to(source,target)
        self.assertEqual(before,self.file.read_bytes())
        self.d._set_category(model.ALL);self.d._category_key(key(ord(',')))
        self.assertIsNone(self.d._moving_category_id)
        self.d._set_category(self.a);self.d._category_key(key(ord(',')))
        self.d._category_choice.SetSelection(0);self.d._on_category_choice(None)
        self.d._category_key(key(ord(',')))
        self.assertEqual(self.store.selected,self.a)
    def test_failed_reorder_does_not_change_memory_or_file(self):
        before=json.loads(json.dumps(self.store.data));raw=self.file.read_bytes()
        with patch.object(model.os,'replace',side_effect=OSError('test write failure')):
            with self.assertRaises(OSError): self.store.move_category_to(self.a,self.c)
        self.assertEqual(self.store.data,before);self.assertEqual(self.file.read_bytes(),raw)
        self.assertFalse(Path(str(self.file)+'.tmp').exists())
    def test_escape_and_tab_cancel_without_changing_category(self):
        for code in (wx.WXK_ESCAPE,wx.WXK_TAB):
            self.d._category_key(key(ord(',')));self.d._category_choice.SetSelection(3)
            self.d._category_key(key(code))
            self.assertIsNone(self.d._moving_category_id)
            self.assertEqual(self.d._category_choice.GetSelection(),1)
            self.assertEqual(self.store.selected,self.a)
    def test_same_position_cancels(self):
        self.d._category_key(key(ord(',')));self.d._category_key(key(ord(',')))
        self.assertIsNone(self.d._moving_category_id)
        self.assertEqual(ui.message.call_args.args,('Move cancelled',))
    def test_leaving_category_list_cancels_move_and_restores_selection(self):
        self.d._category_key(key(ord(',')));self.d._category_choice.SetSelection(3)
        event=types.SimpleNamespace(Skip=Mock())
        self.d._on_category_focus_lost(event)
        self.assertIsNone(self.d._moving_category_id)
        self.assertEqual(self.d._category_choice.GetSelection(),1)
        event.Skip.assert_called_once()
    def test_context_menu_protects_all_and_enables_custom_actions(self):
        self.d._set_category(model.ALL);self.d._show_category_context_menu()
        menu=self.d._category_choice.menu
        self.assertEqual([item.enabled for item in menu.items],[True,False,False,False,False])
        self.assertTrue(menu.destroyed)
        self.d._set_category(self.b);self.d._show_category_context_menu()
        self.assertTrue(all(item.enabled for item in self.d._category_choice.menu.items))
        self.assertIs(focus[0],self.d._category_choice)
    def test_context_menu_new_rename_and_move_call_existing_actions(self):
        self.d._category_prompt=Mock(return_value='D')
        self.d._show_category_context_menu();self.d._category_choice.menu.items[0].action(None)
        self.assertEqual(self.store.name(),'D')
        self.d._category_prompt.return_value='Renamed'
        self.d._show_category_context_menu();self.d._category_choice.menu.items[1].action(None)
        self.assertEqual(self.store.name(),'Renamed')
        self.d._show_category_context_menu();self.d._category_choice.menu.items[3].action(None)
        self.assertEqual([n for _,n in self.store.categories()],['All','A','B','Renamed','C'])
    def test_menu_keys_are_handled_only_for_categories(self):
        for event in (key(wx.WXK_WINDOWS_MENU),key(wx.WXK_F10,shift=True)):
            self.assertTrue(self.d._category_key(event))
        self.assertFalse(self.d._category_key(key(ord(','),ctrl=True)))
    def test_delete_menu_preserves_master_stations_and_returns_to_all(self):
        class Confirm:
            def __init__(self,*args,**kwargs):pass
            def ShowModal(self):return wx.ID_YES
            def Destroy(self):pass
        before=list(self.stations)
        with patch.object(wx,'MessageDialog',Confirm,create=True):
            self.d._show_category_context_menu()
            self.d._category_choice.menu.items[2].action(None)
        self.assertEqual(self.stations,before)
        self.assertEqual(self.store.selected,model.ALL)
        self.assertNotIn(self.a,[cid for cid,_ in self.store.categories()])
        self.assertIs(focus[0],self.d._category_choice)
    def test_station_menu_copy_marked_and_paste_into_empty_category(self):
        self.d._fav_marked={model.station_key(s) for s in self.stations[1:]}
        menu=Menu();self.d._append_category_station_commands(menu)
        menu.items[0].action(None)
        self.d._set_category(self.b);menu=Menu();self.d._append_category_station_commands(menu)
        self.assertFalse(menu.items[0].enabled);self.assertTrue(menu.items[1].enabled)
        menu.items[1].action(None)
        self.assertEqual(self.store.stations(),self.stations[1:])
        menu.items[1].action(None);self.assertEqual(self.store.stations(),self.stations[1:])
        self.d._set_category(model.ALL);menu=Menu();self.d._append_category_station_commands(menu)
        self.assertFalse(menu.items[1].enabled)
    def test_copy_paste_shortcuts_still_work(self):
        self.d._fav_list.SetFocus()
        self.assertTrue(self.d._category_key(key(ord('C'),ctrl=True)))
        self.d._set_category(self.c)
        self.assertTrue(self.d._category_key(key(ord('V'),ctrl=True)))
        self.assertEqual(self.store.stations(),self.stations[:1])
    def test_empty_station_context_menu_exposes_paste(self):
        self.d._category_clipboard=[model.station_key(self.stations[0])]
        self.d._set_category(self.c)
        method=common.methods('radioDialog.py',('_show_station_context_menu',),{'wx':wx})['_show_station_context_menu']
        method(self.d)
        self.assertTrue(self.d._fav_list.menu.items[1].enabled)
        self.assertTrue(self.d._fav_list.menu.destroyed)
    def test_original_mark_messages_once_and_synthetic_events_suppressed(self):
        method=common.methods('radioDialog.py',('_toggle_fav_mark',),{
            '__package__':name,'station_key':model.station_key,'_station_label':lambda s:s['name'],
            '_':lambda s:s,'ui':ui})['_toggle_fav_mark']
        hooks=common.methods('__init__.py',('event_nameChange','event_selection','_category_synthetic_event'),{'__package__':name})
        plugin=types.SimpleNamespace(_dialog=None)
        for method_name,func in hooks.items():setattr(plugin,method_name,types.MethodType(func,plugin))
        native=Mock();obj=types.SimpleNamespace(windowHandle=self.d._fav_list.GetHandle())
        self.d._fav_list.hook=lambda:(plugin.event_nameChange(obj,native),plugin.event_selection(obj,native))
        for expected in ('Marked: Station 0','Unmarked: Station 0'):
            ui.message.reset_mock();method(self.d)
            ui.message.assert_called_once_with(expected);native.assert_not_called()
        announcements.end_quiet();plugin.event_nameChange(obj,native);native.assert_called_once()

if __name__=='__main__':unittest.main()
