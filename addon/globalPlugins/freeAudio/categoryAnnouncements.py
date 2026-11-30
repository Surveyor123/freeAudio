"""Suppress only synthetic list/choice speech during category shortcuts.

No global speech mode change: unrelated controls and direct category browsing
continue through NVDA normally. Explicit ui.message(category name) is unaffected.
"""
import time
import weakref

_quiet = []


def quiet_refresh(dialog):
    global _quiet
    _quiet = [(weakref.ref(dialog), time.monotonic() + 0.4)]


def end_quiet():
    _quiet.clear()


def is_quiet(obj):
    global _quiet
    now = time.monotonic()
    _quiet = [(ref, until) for ref, until in _quiet if ref() is not None and until > now]
    for ref, until in _quiet:
        dialog = ref()
        try:
            if obj.windowHandle in (dialog._fav_list.GetHandle(), dialog._category_choice.GetHandle()):
                return True
        except (AttributeError, RuntimeError):
            pass
    return False
