from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Divider, Header, Text

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "Проверка API и подготовка iOS-интерфейса"
__author__ = "ImNotXinuos"
__version__ = "0.3.0"
__icon__ = "msg_settings"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["appearance", "chats"]


def _inspect_runtime():
    lines = []
    try:
        import hook_utils
        names = sorted(name for name in dir(hook_utils) if not name.startswith("_"))
        lines.append("hook_utils: " + (", ".join(names) if names else "публичных функций нет"))
        lines.append("get_method: " + ("есть" if callable(getattr(hook_utils, "get_method", None)) else "НЕТ"))
        lines.append("find_class: " + ("есть" if callable(getattr(hook_utils, "find_class", None)) else "НЕТ"))
    except Exception as exc:
        lines.append("hook_utils: ошибка импорта: " + repr(exc))

    try:
        import base_plugin
        lines.append("BasePlugin.hook_method: " + ("есть" if callable(getattr(base_plugin.BasePlugin, "hook_method", None)) else "НЕТ"))
        lines.append("MethodHook: " + ("есть" if hasattr(base_plugin, "MethodHook") else "НЕТ"))
    except Exception as exc:
        lines.append("base_plugin: ошибка проверки: " + repr(exc))

    try:
        from hook_utils import find_class
        dialogs = find_class("org.telegram.ui.DialogsActivity")
        lines.append("DialogsActivity: " + ("найден" if dialogs is not None else "не найден"))
    except Exception as exc:
        lines.append("DialogsActivity: проверка недоступна: " + repr(exc))

    return "\\n".join(lines)


class AyuGramUltimatePlugin(BasePlugin):
    """Диагностика реального SDK AyuGram перед включением UI-хуков."""

    def on_plugin_load(self):
        self._runtime_report = _inspect_runtime()
        self.logger.info("AyuGram Ultimate 0.3.0: проверка runtime завершена")
        self.logger.info(self._runtime_report)

    def on_plugin_unload(self):
        self.logger.info("AyuGram Ultimate выгружен")

    def create_settings(self) -> List[Any]:
        report = getattr(self, "_runtime_report", "Проверка ещё не запускалась.")
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="Подготовка интерфейса в стиле iOS 26",
                subtext="Сборка проверяет доступные функции SDK именно в твоём AyuGram. Визуальные хуки пока не включены, чтобы не вызвать вылет приложения.",
                icon="msg_info",
            ),
            Divider(text="Результат проверки API"),
            Text(text=report, icon="msg_settings"),
            Divider(),
            Text(
                text="Следующий этап — подключение совместимых хуков списка чатов и экранов.",
                subtext="Отчёт выше покажет, какие методы доступны в установленной сборке.",
                icon="msg_info",
            ),
        ]
