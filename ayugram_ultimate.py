from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Divider, Header, Text
from hook_utils import find_class
from java import jclass

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "Настройка интерфейса AyuGram в стиле iOS"
__author__ = "anthysia"
__version__ = "0.5.0"
__icon__ = "msg_settings"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["appearance", "chats"]


class AyuGramUltimatePlugin(BasePlugin):
    """
    Первый экспериментальный визуальный хук.
    Не использует отсутствующий в AyuGram get_method.
    """

    def on_plugin_load(self):
        self._hook_status = "Хук ещё не установлен"
        try:
            dialogs_class = find_class("org.telegram.ui.DialogsActivity")
            context_class = jclass("android.content.Context").class_
            if dialogs_class is None:
                raise RuntimeError("DialogsActivity не найден")

            # Ищем createView(Context) через Java reflection.
            java_class = dialogs_class.class_
            method = java_class.getDeclaredMethod("createView", context_class)
            method.setAccessible(True)

            def after_create_view(param):
                try:
                    root = param.getResult()
                    if root is not None:
                        # Мягкая базовая подложка в духе iOS grouped surfaces.
                        root.setBackgroundColor(0xFFF2F2F7)
                except Exception as exc:
                    self.logger.warning("Не удалось оформить список чатов: " + repr(exc))

            handle = self.hook_method(method, after=after_create_view)
            if handle is None:
                raise RuntimeError("AyuGram не установил хук createView(Context)")

            self._dialogs_hook = handle
            self._hook_status = "Хук списка чатов установлен"
            self.logger.info("AyuGram Ultimate 0.5.0: createView(Context) hooked")
        except Exception as exc:
            self._hook_status = "Хук не установлен: " + repr(exc)
            self.logger.error("AyuGram Ultimate: " + self._hook_status)

    def on_plugin_unload(self):
        self.logger.info("AyuGram Ultimate выгружен")

    def create_settings(self) -> List[Any]:
        status = getattr(self, "_hook_status", "Статус пока неизвестен")
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="iOS Edition — экспериментальная сборка",
                subtext="Версия 0.5.0. Первый визуальный эксперимент затрагивает фон корневого экрана списка чатов.",
                icon="msg_info",
            ),
            Divider(text="Состояние визуальных изменений"),
            Text(
                text=status,
                subtext="Если хук не установился, подробная причина будет записана в журнал плагина.",
                icon="msg_settings",
            ),
            Divider(),
            Text(
                text="Важно",
                subtext="Это ещё не полная копия iOS. Остальные экраны, панели, ячейки и навигация пока не переработаны.",
                icon="msg_info",
            ),
        ]
