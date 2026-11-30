"""Keyboard-only category UI layered on the existing Favourites page."""
import wx
import ui
import addonHandler
addonHandler.initTranslation()
_ = globals()["_"]
ngettext = globals().get("ngettext", lambda s, p, n: s if n == 1 else p)
from .favoriteCategories import ALL, station_key
from .categoryAnnouncements import quiet_refresh, end_quiet


class FavoriteCategoryUI:
    def _sync_playing_favorite(self, station):
        """Follow explicit playback navigation without changing category/focus."""
        if not isinstance(station, dict) or not station_key(station):
            return False
        key = station_key(station)
        if not any(station_key(s) == key for s in self._categories.stations()):
            return False
        visible = getattr(self, "_fav_filtered", [])
        index = next((i for i, s in enumerate(visible) if station_key(s) == key), None)
        quiet_refresh(self)
        if index is None:
            self._fav_filter.ChangeValue("")
            self._refresh_fav_list_no_select()
            index = next((i for i, s in enumerate(self._fav_filtered) if station_key(s) == key), None)
        if index is None:
            return False
        self._fav_list.SetSelection(index)
        self._category_restore = False
        self._category_pending_key = None
        self._save_category_position()
        self._update_fav_button()
        self._update_save_audio_btn()
        return True

    @property
    def _categories(self):
        return self._manager.favorite_categories

    def _build_category_controls(self, sizer):
        self._category_clipboard = []
        self._category_restore = True
        self._category_pending_key = None
        sizer.Add(wx.StaticText(self._fav_panel, label=_("&Category")), 0, wx.LEFT | wx.TOP, 5)
        self._category_choice = wx.Choice(self._fav_panel)
        self._category_choice.SetName(_("Category"))
        sizer.Add(self._category_choice, 0, wx.EXPAND | wx.ALL, 5)
        self._category_choice.Bind(wx.EVT_CHOICE, self._on_category_choice)
        row = wx.BoxSizer(wx.HORIZONTAL)
        self._category_buttons = {}
        for label, action in ((_("New category..."), self._new_category),
                              (_("Rename category..."), self._rename_category),
                              (_("Delete category..."), self._delete_category),
                              (_("Move category up"), lambda e: self._move_category(-1)),
                              (_("Move category down"), lambda e: self._move_category(1))):
            button = wx.Button(self._fav_panel, label=label)
            button.SetName(label)
            button.Bind(wx.EVT_BUTTON, action)
            row.Add(button, 0, wx.RIGHT, 4)
            self._category_buttons[label] = button
        sizer.Add(row, 0, wx.ALL, 5)
        actions = wx.BoxSizer(wx.HORIZONTAL)
        for label, action in ((_("Copy marked stations (Ctrl+C)"), self._copy_category_stations),
                              (_("Paste stations (Ctrl+V)"), self._paste_category_stations)):
            button = wx.Button(self._fav_panel, label=label)
            button.SetName(label)
            button.Bind(wx.EVT_BUTTON, action)
            actions.Add(button, 0, wx.RIGHT, 4)
        sizer.Add(actions, 0, wx.ALL, 5)
        self._update_category_choice()

    def _category_action(self, action):
        try:
            return action()
        except ValueError:
            wx.MessageBox(_("Use a nonempty, unique category name. All cannot be changed."),
                          _("Categories"), wx.OK | wx.ICON_ERROR, self)
            return None
        except (OSError, StopIteration) as exc:
            wx.MessageBox(_("Could not save categories: %s") % exc, _("Categories"), wx.OK | wx.ICON_ERROR, self)
            return None

    def _update_category_choice(self):
        categories = self._categories.categories()
        self._category_ids = [cid for cid, name in categories]
        labels = []
        for cid, name in categories:
            count = len(self._categories.stations(cid))
            labels.append(ngettext("%(category)s, %(count)d station", "%(category)s, %(count)d stations", count)
                          % {"category": _("All") if cid == ALL else name, "count": count})
        choice = self._category_choice
        if choice.GetItems() != labels:
            choice.SetItems(labels)
        selected = self._category_ids.index(self._categories.selected)
        if choice.GetSelection() != selected:
            choice.SetSelection(selected)
        custom = self._categories.selected != ALL
        for label in (_("Rename category..."), _("Delete category...")):
            self._category_buttons[label].Enable(custom)
        self._category_buttons[_("Move category up")].Enable(custom and selected > 1)
        self._category_buttons[_("Move category down")].Enable(custom and selected < len(categories) - 1)
        if hasattr(self, "_del_btn") and self._notebook.GetSelection() == 1:
            self._del_btn.SetLabel(_("Remove from category") if custom else _("Delete Station"))

    def _save_category_position(self):
        i = self._fav_list.GetSelection()
        visible = getattr(self, "_fav_filtered", [])
        if 0 <= i < len(visible):
            try:
                self._categories.remember(visible[i])
            except OSError:
                # Browsing/playback must stay usable if the config drive fails.
                import logging
                logging.getLogger(__name__).warning("Could not save category position", exc_info=True)

    def _set_category(self, cid, quiet=False):
        self._save_category_position()
        if quiet:
            quiet_refresh(self)
        try:
            self._categories.select(cid)
        except OSError as exc:
            ui.message(_("Could not save category: %s") % exc)
            return False
        self._category_restore = True
        self._category_pending_key = self._categories.position()
        self._fav_marked.clear()
        self._moving_station_index = -1
        self._fav_pending_name = ""
        self._fav_filter.ChangeValue("")
        if quiet:
            self._refresh_fav_list_no_select()
            # Retain the per-category cursor while the targeted NVDA event
            # filter suppresses only this programmatic refresh's speech.
            visible = getattr(self, "_fav_filtered", [])
            if visible:
                key = self._categories.position()
                index = next((i for i, s in enumerate(visible) if station_key(s) == key), 0)
                self._fav_list.SetSelection(index)
            self._category_restore = False
            self._category_pending_key = None
        else:
            self._refresh_fav_list()
        self._update_category_choice()
        return True

    def _on_category_choice(self, event):
        end_quiet()
        i = self._category_choice.GetSelection()
        if 0 <= i < len(self._category_ids):
            self._set_category(self._category_ids[i])
        # Native Choice speech supplies name and count. No ui.message duplicate.

    def switch_favorite_category(self, direction):
        ids = [cid for cid, name in self._categories.categories()]
        return self._set_category(ids[(ids.index(self._categories.selected) + direction) % len(ids)], quiet=True)

    def _category_prompt(self, title, value=""):
        dlg = wx.TextEntryDialog(self, _("Category name:"), title, value)
        try:
            return dlg.GetValue().strip() if dlg.ShowModal() == wx.ID_OK else None
        finally:
            dlg.Destroy()

    def _new_category(self, event):
        name = self._category_prompt(_("New category"))
        if name is not None:
            cid = self._category_action(lambda: self._categories.create(name))
            if cid:
                self._set_category(cid)
                self._category_choice.SetFocus()

    def _rename_category(self, event):
        cid = self._categories.selected
        if cid == ALL:
            return
        name = self._category_prompt(_("Rename category"), self._categories.name())
        if name is not None:
            self._category_action(lambda: self._categories.rename(cid, name))
            self._update_category_choice()
            self._category_choice.SetFocus()

    def _delete_category(self, event):
        cid = self._categories.selected
        if cid == ALL:
            return
        dlg = wx.MessageDialog(self, _('Delete category "%s"? Stations remain in All.') % self._categories.name(),
                               _("Delete category"), wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION)
        try:
            if dlg.ShowModal() != wx.ID_YES:
                return
        finally:
            dlg.Destroy()
        self._save_category_position()
        self._category_action(lambda: self._categories.delete(cid))
        self._category_restore = True
        self._fav_marked.clear()
        self._moving_station_index = -1
        self._refresh_fav_list()
        self._update_category_choice()
        self._category_choice.SetFocus()

    def _move_category(self, direction):
        self._category_action(lambda: self._categories.move_category(self._categories.selected, direction))
        self._update_category_choice()
        self._category_choice.SetFocus()

    def _copy_category_stations(self, event=None):
        visible = getattr(self, "_fav_filtered", [])
        marked = self._fav_marked
        stations = [s for s in self._categories.stations() if station_key(s) in marked] if marked else []
        if not stations and not marked:
            i = self._fav_list.GetSelection()
            stations = visible[i:i + 1] if i >= 0 else []
        self._category_clipboard = list(dict.fromkeys(station_key(s) for s in stations if station_key(s)))
        ui.message(ngettext("%d station copied", "%d stations copied", len(self._category_clipboard)) % len(self._category_clipboard))

    def _paste_category_stations(self, event=None):
        if self._categories.selected == ALL:
            ui.message(_("All already contains every favourite station"))
            return
        if not self._category_clipboard:
            ui.message(_("No stations copied"))
            return
        count = self._category_action(lambda: self._categories.add(self._categories.selected, self._category_clipboard))
        if count is not None:
            self._refresh_fav_list()
            self._update_category_choice()
            ui.message(ngettext("%(count)d station added to %(category)s", "%(count)d stations added to %(category)s", count)
                       % {"count": count, "category": self._categories.name()})

    def _remove_category_stations(self):
        visible = list(getattr(self, "_fav_filtered", []))
        index = max(0, self._fav_list.GetSelection())
        # Prefer the current/succeeding surviving row, then preceding rows.
        restore_keys = [station_key(s) for s in visible[index:] + list(reversed(visible[:index]))]
        stations = [s for s in self._categories.stations() if station_key(s) in self._fav_marked]
        if not self._fav_marked:
            i = self._fav_list.GetSelection()
            stations = visible[i:i + 1] if i >= 0 else []
        if not stations:
            return
        dlg = wx.MessageDialog(self, ngettext("Remove %(count)d station from %(category)s? It remains in All.",
                                        "Remove %(count)d stations from %(category)s? They remain in All.", len(stations))
                               % {"count": len(stations), "category": self._categories.name()},
                               _("Remove from category"), wx.YES_NO | wx.NO_DEFAULT | wx.ICON_QUESTION)
        try:
            if dlg.ShowModal() != wx.ID_YES:
                return
        finally:
            dlg.Destroy()
        count = self._category_action(lambda: self._categories.remove(self._categories.selected, [station_key(s) for s in stations]))
        if count is not None:
            self._fav_marked.clear()
            self._refresh_fav_list_no_select()
            remaining = {station_key(s): i for i, s in enumerate(self._fav_filtered)}
            restore = next((remaining[key] for key in restore_keys if key in remaining), 0)
            if self._fav_list.GetCount():
                self._fav_list.SetSelection(restore)
                self._save_category_position()
                self._fav_list.SetFocus()
            else:
                self._play_btn.SetFocus()
            self._update_fav_button()
            self._update_save_audio_btn()
            self._update_category_choice()
            ui.message(ngettext("%(count)d station removed from %(category)s", "%(count)d stations removed from %(category)s", count)
                       % {"count": count, "category": self._categories.name()})

    def _category_key(self, event):
        end_quiet()
        if (self._notebook.GetSelection() == 1 and wx.Window.FindFocus() == self._fav_list
                and event.ControlDown() and not event.AltDown() and not event.ShiftDown()):
            key = event.GetKeyCode()
            if key == ord("C"):
                self._copy_category_stations()
                return True
            if key == ord("V"):
                self._paste_category_stations()
                return True
        return False


    def _prepare_favorite_help(self):
        end_quiet()
        seen = getattr(self, "_favorite_help_seen", set())
        self._favorite_help_pending = self._categories.selected not in seen
        self._favorite_help_category = self._categories.selected

    def _speak_favorite_help(self):
        if not self._fav_list.GetCount():
            return
        import speech
        # Translators: Short keyboard help in the master All favourites list.
        text = _("Period selects stations. Control+C copies. Comma changes station order.")
        if self._categories.selected != ALL:
            # Translators: Short keyboard help in a custom favourite category.
            text = _("Period selects stations. Control+C copies. Control+V adds to a category. Comma changes station order.")
        self._favorite_help_pending = False
        seen = getattr(self, "_favorite_help_seen", set())
        seen.add(self._categories.selected)
        self._favorite_help_seen = seen
        ui.message(text, speechPriority=speech.Spri.NORMAL)

    def _after_favorite_station_focus(self, obj):
        if not getattr(self, "_favorite_help_pending", False):
            return
        if self._favorite_help_category != self._categories.selected:
            self._favorite_help_pending = False
            return
        if self._notebook.GetSelection() != 1 or wx.Window.FindFocus() != self._fav_list:
            return
        import api
        import controlTypes
        if (obj.windowHandle != self._fav_list.GetHandle()
                or obj.role != controlTypes.Role.LISTITEM or api.getFocusObject() != obj):
            return
        self._speak_favorite_help()
