from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Divider, Header, Selector, Switch, Text

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "iOS-inspired interface customization for AyuGram"
__author__ = "ImNotXinuos"
__version__ = "0.1.0"
__icon__ = "msg_settings"
__app_version__ = ">=12.5.1"
__sdk_version__ = ">=1.4.4.3"


class AyuGramUltimatePlugin(BasePlugin):
    """Initial plugin shell and persistent UI preference page.

    Visual hooks are deliberately added in separate, tested milestones:
    Telegram UI internals vary between client versions, so guessing class
    names or replacing views globally would risk crashes and broken screens.
    """

    def on_plugin_load(self):
        self.logger.info("AyuGram Ultimate loaded (settings foundation 0.1.0)")

    def create_settings(self) -> List[Any]:
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="iOS-inspired interface",
                subtext="The project is being built in stages. This version installs the plugin and stores appearance preferences; visual changes are not active yet.",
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
                subtext="Preference for the future panel and card styling.",
                icon="msg_settings",
            ),
            Switch(
                key="frosted_surfaces",
                text="Frosted glass surfaces",
                default=True,
                subtext="Preference for the future translucent surface styling.",
                icon="msg_settings",
            ),
            Divider(text="Interface sections"),
            Switch(
                key="ios_chat_list",
                text="iOS-style chat list",
                default=True,
                icon="msg_discussion",
            ),
            Switch(
                key="ios_chat_screen",
                text="iOS-style chat screen",
                default=True,
                icon="msg_message",
            ),
            Switch(
                key="ios_navigation",
                text="iOS-style navigation",
                default=True,
                icon="msg_folder",
            ),
            Switch(
                key="ios_settings",
                text="iOS-style settings",
                default=True,
                icon="msg_settings",
            ),
            Switch(
                key="ios_profile",
                text="iOS-style profile",
                default=True,
                icon="msg_user",
            ),
            Divider(),
            Text(
                text="Build status: foundation",
                subtext="Next: inspect and hook the actual AyuGram UI components, then test each screen on-device.",
                icon="msg_info",
            ),
        ]
