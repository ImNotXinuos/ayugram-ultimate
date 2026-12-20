from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Divider, Header, Text
from hook_utils import find_class, get_private_field
from java import jclass

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "iOS-inspired оформление списка чатов"
__author__ = "anthysia"
__version__ = "0.6.1"
__icon__ = "msg_settings"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["appearance", "chats"]


class AyuGramUltimatePlugin(BasePlugin):
    IOS_BACKGROUND = 0xFFF2F2F7

    def _copy_diagnostic(self, view):
        try:
            context = view.getContext()
            clipboard = context.getSystemService("clipboard")
            clip_data = jclass("android.content.ClipData").newPlainText(
                "AyuGram Ultimate diagnostic",
                getattr(self, "_diagnostic_text", "Диагностика пока недоступна")
            )
            clipboard.setPrimaryClip(clip_data)
            self.logger.info("AyuGram Ultimate: diagnostic copied")
        except Exception as exc:
            self.logger.error("Не удалось скопировать диагностику: " + repr(exc))

    def on_plugin_load(self):
        self._hook_status = "Установка визуального оформления…"
        self._diagnostic_text = "Диагностика: установка хука ещё не завершена"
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

                    action_bar = get_private_field(fragment, "actionBar")
                    if action_bar is not None:
                        action_bar.setBackgroundColor(self.IOS_BACKGROUND)
                        changed.append("верхняя панель")

                    self._hook_status = (
                        "Оформление применено: " + ", ".join(changed)
                        if changed else "Экран создан, но элементы для оформления не найдены"
                    )
                    self._diagnostic_text = self._hook_status
                    self.logger.info("AyuGram Ultimate 0.6.1: " + self._hook_status)
                except Exception as exc:
                    self._hook_status = "Ошибка применения оформления: " + repr(exc)
                    self._diagnostic_text = self._hook_status
                    self.logger.error("AyuGram Ultimate: " + self._hook_status)

            handle = self.hook_method(method, after=after_create_view)
            if handle is None:
                raise RuntimeError("AyuGram не установил хук createView(Context)")

            self._dialogs_hook = handle
            self._hook_status = "Хук экрана чатов установлен; оформление применится при открытии списка"
            self._diagnostic_text = self._hook_status
            self.logger.info("AyuGram Ultimate 0.6.1: dialogs screen hook installed")
        except Exception as exc:
            self._hook_status = "Хук не установлен: " + repr(exc)
            self._hook_error = repr(exc)
            self._diagnostic_text = self._hook_status
            self.logger.error("AyuGram Ultimate: " + self._hook_status)

    def on_plugin_unload(self):
        self.logger.info("AyuGram Ultimate выгружен")

    def create_settings(self) -> List[Any]:
        status = getattr(self, "_hook_status", "Статус пока неизвестен")
        diagnostic = getattr(self, "_diagnostic_text", status)
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="iOS Edition 0.6.1",
                subtext="Экспериментальное оформление экрана списка чатов.",
                icon="msg_info",
            ),
            Divider(text="Состояние"),
            Text(
                text=status,
                subtext="Подробности ниже.",
                icon="msg_settings",
            ),
            Text(
                text="СКОПИРОВАТЬ ДИАГНОСТИКУ",
                subtext="Нажми на эту строку — текст ошибки скопируется в буфер обмена.",
                icon="msg_copy",
                accent=True,
                on_click=self._copy_diagnostic,
            ),
            Divider(),
            Text(
                text="Что пока не изменено",
                subtext="Пузыри сообщений, строки чатов, нижняя навигация, настройки и профиль.",
                icon="msg_info",
            ),
        ]
