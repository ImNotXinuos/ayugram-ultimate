from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Divider, Header, Text
from hook_utils import find_class, get_private_field
from java import jclass

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "iOS-inspired оформление списка чатов"
__author__ = "anthysia"
__version__ = "0.6.0"
__icon__ = "msg_settings"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["appearance", "chats"]


class AyuGramUltimatePlugin(BasePlugin):
    # iOS-style grouped background. This first pass deliberately changes only
    # the dialogs screen and does not touch message cells or other screens.
    IOS_BACKGROUND = 0xFFF2F2F7

    def on_plugin_load(self):
        self._hook_status = "Установка визуального оформления…"
        self._hook_error = ""
        try:
            dialogs_class = find_class("org.telegram.ui.DialogsActivity")
            context_class = jclass("android.content.Context").class_
            if dialogs_class is None:
                raise RuntimeError("DialogsActivity не найден")

            method = dialogs_class.class_.getDeclaredMethod("createView", context_class)
            method.setAccessible(True)

            def after_create_view(param):
                try:
                    fragment = param.getThisObject()
                    root = param.getResult()

                    changed = []
                    if root is not None:
                        root.setBackgroundColor(self.IOS_BACKGROUND)
                        changed.append("фон экрана")

                    # DialogsActivity owns its ActionBar as a private field.
                    # Styling it makes the change visible at the top of the chat list.
                    action_bar = get_private_field(fragment, "actionBar")
                    if action_bar is not None:
                        action_bar.setBackgroundColor(self.IOS_BACKGROUND)
                        changed.append("верхняя панель")

                    self._hook_status = (
                        "Оформление применено: " + ", ".join(changed)
                        if changed else "Экран создан, но элементы для оформления не найдены"
                    )
                    self.logger.info("AyuGram Ultimate 0.6.0: " + self._hook_status)
                except Exception as exc:
                    self._hook_status = "Ошибка применения оформления: " + repr(exc)
                    self.logger.error("AyuGram Ultimate: " + self._hook_status)

            handle = self.hook_method(method, after=after_create_view)
            if handle is None:
                raise RuntimeError("AyuGram не установил хук createView(Context)")

            self._dialogs_hook = handle
            self._hook_status = "Хук экрана чатов установлен; оформление применится при открытии списка"
            self.logger.info("AyuGram Ultimate 0.6.0: dialogs screen hook installed")
        except Exception as exc:
            self._hook_status = "Хук не установлен: " + repr(exc)
            self._hook_error = repr(exc)
            self.logger.error("AyuGram Ultimate: " + self._hook_status)

    def on_plugin_unload(self):
        self.logger.info("AyuGram Ultimate выгружен")

    def create_settings(self) -> List[Any]:
        status = getattr(self, "_hook_status", "Статус пока неизвестен")
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="iOS Edition 0.6.0",
                subtext="Обновлён первый экран: светлая сгруппированная подложка и верхняя панель списка чатов в стиле iOS.",
                icon="msg_info",
            ),
            Divider(text="Состояние"),
            Text(
                text=status,
                subtext="Если оформление не применилось, открой журнал плагина и пришли текст ошибки.",
                icon="msg_settings",
            ),
            Divider(),
            Text(
                text="Что пока не изменено",
                subtext="Пузыри сообщений, строки чатов, нижняя навигация, настройки и профиль будут отдельными этапами.",
                icon="msg_info",
            ),
        ]
