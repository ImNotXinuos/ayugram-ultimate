from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Divider, Header, Selector, Switch, Text

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "Настройка интерфейса AyuGram в стиле iOS"
__author__ = "ImNotXinuos"
__version__ = "0.2.2"
__icon__ = "msg_settings"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["appearance", "chats"]


class AyuGramUltimatePlugin(BasePlugin):
    """
    Русифицированная диагностическая сборка.
    Визуальные хуки пока отключены: API reflection в AyuGram 13.1.1
    необходимо проверить по фактическому runtime пользователя.
    """

    def on_plugin_load(self):
        self.logger.info("AyuGram Ultimate 0.2.2 загружен (режим совместимости)")

    def on_plugin_unload(self):
        self.logger.info("AyuGram Ultimate выгружен")

    def create_settings(self) -> List[Any]:
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="Интерфейс в стиле iOS 26",
                subtext="Сейчас это диагностическая сборка: плагин загружается, но внешний вид экранов пока не меняет.",
                icon="msg_info",
            ),
            Divider(text="Внешний вид — пока не активен"),
            Selector(
                key="appearance_mode",
                text="Стиль интерфейса",
                default=0,
                items=["iOS 26", "iOS 18", "Классический AyuGram"],
                icon="msg_theme",
            ),
            Selector(
                key="color_mode",
                text="Цветовая схема",
                default=0,
                items=["Автоматически", "Светлая", "Тёмная"],
                icon="msg_color",
            ),
            Switch(
                key="ios_chat_list",
                text="Список чатов в стиле iOS",
                default=True,
                subtext="Переключатель пока не влияет на интерфейс.",
                icon="msg_discussion",
            ),
            Switch(
                key="frosted_surfaces",
                text="Эффект матового стекла",
                default=True,
                subtext="Эффект пока не реализован.",
                icon="msg_settings",
            ),
            Divider(text="Будущие разделы"),
            Switch(key="ios_chat_screen", text="Экран чата в стиле iOS", default=True, icon="msg_message"),
            Switch(key="ios_navigation", text="Навигация в стиле iOS", default=True, icon="msg_folder"),
            Switch(key="ios_settings", text="Настройки в стиле iOS", default=True, icon="msg_settings"),
            Switch(key="ios_profile", text="Профиль в стиле iOS", default=True, icon="msg_user"),
            Divider(),
            Text(
                text="Статус: режим совместимости",
                subtext="Версия 0.2.2 исправляет язык настроек. Визуальные изменения появятся только после проверки и подключения совместимых хуков.",
                icon="msg_info",
            ),
        ]
