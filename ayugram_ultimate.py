from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Divider, Header, Selector, Switch, Text

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "iOS-inspired interface customization for AyuGram"
__author__ = "ImNotXinuos"
__version__ = "0.1.1"
__icon__ = "msg_settings"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.4.3"


class AyuGramUltimatePlugin(BasePlugin):
    """Plugin foundation pinned to the user's AyuGram 13.1.1 baseline.

    This release intentionally does not install speculative UI hooks.
    Telegram UI internals must be checked against the exact client build
    before changing views, so an unsupported hook cannot crash the app.
    """

    def on_plugin_load(self):
        self.logger.info("AyuGram Ultimate 0.1.1 loaded for AyuGram 13.1.1+")

    def create_settings(self) -> List[Any]:
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="iOS-inspired interface",
                subtext="Compatibility foundation for AyuGram 13.1.1. Visual modules are being added only after their target UI methods are verified.",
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
                key="rounded_panels",
                text="Rounded panels",
                default=True,
                subtext="Reserved preference for the upcoming visual layer.",
                icon="msg_settings",
            ),
            Switch(
                key="frosted_surfaces",
                text="Frosted glass surfaces",
                default=True,
                subtext="Reserved preference for the upcoming visual layer.",
                icon="msg_settings",
            ),
            Divider(text="Interface sections"),
            Switch(key="ios_chat_list", text="iOS-style chat list", default=True, icon="msg_discussion"),
            Switch(key="ios_chat_screen", text="iOS-style chat screen", default=True, icon="msg_message"),
            Switch(key="ios_navigation", text="iOS-style navigation", default=True, icon="msg_folder"),
            Switch(key="ios_settings", text="iOS-style settings", default=True, icon="msg_settings"),
            Switch(key="ios_profile", text="iOS-style profile", default=True, icon="msg_user"),
            Divider(),
            Text(
                text="Build status: compatibility foundation",
                subtext="Next: verify live UI class signatures on the 13.1.1 build, then implement reversible visual hooks screen by screen.",
                icon="msg_info",
            ),
        ]
