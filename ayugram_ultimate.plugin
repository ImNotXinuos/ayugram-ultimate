from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Divider, Header, Selector, Switch, Text

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "iOS-inspired interface customization for AyuGram"
__author__ = "ImNotXinuos"
__version__ = "0.2.1"
__icon__ = "msg_settings"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["appearance", "chats"]


class AyuGramUltimatePlugin(BasePlugin):
    """
    Compatibility recovery build.

    The previous build imported get_method from hook_utils, but the user's
    AyuGram runtime does not export that symbol. UI hooks are intentionally
    disabled until the exact runtime reflection API is verified.
    """

    def on_plugin_load(self):
        self.logger.info("AyuGram Ultimate 0.2.1 loaded (safe compatibility mode)")

    def on_plugin_unload(self):
        self.logger.info("AyuGram Ultimate unloaded")

    def create_settings(self) -> List[Any]:
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="iOS 26-inspired interface",
                subtext="Compatibility recovery build. The plugin should now load without the missing hook_utils.get_method import.",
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
                text="iOS-style chat list",
                default=True,
                subtext="Visual hook is temporarily disabled while the reflection API is verified for this AyuGram build.",
                icon="msg_discussion",
            ),
            Switch(
                key="frosted_surfaces",
                text="Frosted glass surfaces",
                default=True,
                subtext="Visual implementation is not active yet.",
                icon="msg_settings",
            ),
            Divider(text="Planned modules"),
            Switch(key="ios_chat_screen", text="iOS-style chat screen", default=True, icon="msg_message"),
            Switch(key="ios_navigation", text="iOS-style navigation", default=True, icon="msg_folder"),
            Switch(key="ios_settings", text="iOS-style settings", default=True, icon="msg_settings"),
            Switch(key="ios_profile", text="iOS-style profile", default=True, icon="msg_user"),
            Divider(),
            Text(
                text="Build status: compatibility recovery",
                subtext="This build removes the unsupported import that caused the plugin loader exception. It does not yet change the app screens.",
                icon="msg_info",
            ),
        ]
