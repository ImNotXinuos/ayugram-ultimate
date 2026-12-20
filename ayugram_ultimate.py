from typing import Any, List

from base_plugin import BasePlugin, MethodHook
from hook_utils import get_method
from ui.settings import Divider, Header, Selector, Switch, Text

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "iOS-inspired interface customization for AyuGram"
__author__ = "ImNotXinuos"
__version__ = "0.2.0"
__icon__ = "msg_settings"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["appearance", "chats"]


class _DialogsResumeHook(MethodHook):
    def __init__(self, plugin):
        self.plugin = plugin

    def after_hooked_method(self, param):
        try:
            fragment = param.thisObject
            root = fragment.getView()
            if root is None:
                return
            self.plugin._visit_view_tree(root, 0)
        except Exception as exc:
            self.plugin.logger.warning(f"Chat-list styling skipped safely: {exc}")


class AyuGramUltimatePlugin(BasePlugin):
    """First reversible visual prototype for the AyuGram 13.1.1 UI."""

    def __init__(self):
        super().__init__()
        self._dialogs_hook = None
        self._original_padding = {}

    def on_plugin_load(self):
        self.logger.info("AyuGram Ultimate 0.2.0 loaded")
        if self.get_setting("ios_chat_list", True):
            self._install_chat_list_hook()

    def _install_chat_list_hook(self):
        try:
            method = get_method("org.telegram.ui.DialogsActivity", "onResume")
            if method is None:
                self.logger.warning(
                    "DialogsActivity.onResume was not found; chat-list styling remains disabled."
                )
                return
            self._dialogs_hook = self.hook_method(method, _DialogsResumeHook(self))
            if self._dialogs_hook:
                self.logger.info("Chat-list appearance hook installed")
            else:
                self.logger.warning("Chat-list appearance hook could not be installed")
        except Exception:
            self.logger.exception("Failed to install chat-list appearance hook")

    def _visit_view_tree(self, view, depth):
        if view is None or depth > 9:
            return

        try:
            class_name = str(view.getClass().getName())
        except Exception:
            class_name = ""

        if class_name.endswith("RecyclerListView"):
            self._apply_list_inset(view)

        # ViewGroup exposes these methods; leaf views simply raise and stop.
        try:
            child_count = min(int(view.getChildCount()), 250)
            for index in range(child_count):
                self._visit_view_tree(view.getChildAt(index), depth + 1)
        except Exception:
            return

    def _apply_list_inset(self, view):
        try:
            key = int(view.hashCode())
            if key not in self._original_padding:
                self._original_padding[key] = (
                    view,
                    int(view.getPaddingLeft()),
                    int(view.getPaddingTop()),
                    int(view.getPaddingRight()),
                    int(view.getPaddingBottom()),
                )

            density = float(view.getResources().getDisplayMetrics().density)
            inset = int(8.0 * density + 0.5)
            left = max(int(view.getPaddingLeft()), inset)
            right = max(int(view.getPaddingRight()), inset)
            top = int(view.getPaddingTop())
            bottom = int(view.getPaddingBottom())

            if left != int(view.getPaddingLeft()) or right != int(view.getPaddingRight()):
                view.setPadding(left, top, right, bottom)
                view.requestLayout()
        except Exception as exc:
            self.logger.debug(f"Could not style one chat list: {exc}")

    def on_plugin_unload(self):
        # Restore every list view touched by this plugin before it is disabled.
        for item in list(self._original_padding.values()):
            try:
                view, left, top, right, bottom = item
                view.setPadding(left, top, right, bottom)
                view.requestLayout()
            except Exception:
                pass
        self._original_padding.clear()
        self.logger.info("AyuGram Ultimate unloaded; original list padding restored")

    def create_settings(self) -> List[Any]:
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="iOS 26-inspired interface",
                subtext="The first visual prototype adds subtle side insets to the chat list. More screens will be implemented in separate tested stages.",
                icon="msg_info",
            ),
            Divider(text="Appearance"),
            Selector(
                key="appearance_mode",
                text="Interface style",
                default=0,
                items=["iOS 26", "iOS 18", "Classic AyuGram"],
                icon="msg_theme",
            ),
            Selector(
                key="color_mode",
                text="Color scheme",
                default=0,
                items=["Automatic", "Light", "Dark"],
                icon="msg_color",
            ),
            Switch(
                key="ios_chat_list",
                text="iOS-style chat list spacing",
                default=True,
                subtext="Adds an 8 dp horizontal inset to the chat list. Disable and reload the plugin to restore the original layout.",
                icon="msg_discussion",
            ),
            Switch(
                key="frosted_surfaces",
                text="Frosted glass surfaces",
                default=True,
                subtext="Reserved for the upcoming visual layer.",
                icon="msg_settings",
            ),
            Divider(text="Coming next"),
            Switch(key="ios_chat_screen", text="iOS-style chat screen", default=True, icon="msg_message"),
            Switch(key="ios_navigation", text="iOS-style navigation", default=True, icon="msg_folder"),
            Switch(key="ios_settings", text="iOS-style settings", default=True, icon="msg_settings"),
            Switch(key="ios_profile", text="iOS-style profile", default=True, icon="msg_user"),
            Divider(),
            Text(
                text="Build status: chat-list prototype",
                subtext="This is an initial layout adjustment, not yet a complete iPhone replica. The original padding is restored when the plugin unloads.",
                icon="msg_info",
            ),
        ]
