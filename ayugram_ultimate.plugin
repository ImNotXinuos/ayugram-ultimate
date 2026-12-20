from typing import Any, List

from base_plugin import BasePlugin
from ui.settings import Divider, Header, Text

__id__ = "ayugram_ultimate"
__name__ = "AyuGram Ultimate — iOS Edition"
__description__ = "Просмотр и копирование сведений о SDK AyuGram"
__author__ = "ImNotXinuos"
__version__ = "0.4.0"
__icon__ = "msg_settings"
__app_version__ = ">=13.1.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["appearance", "chats"]


def _inspect_runtime():
    lines = []
    try:
        import hook_utils
        names = sorted(name for name in dir(hook_utils) if not name.startswith("_"))
        lines.append("hook_utils:")
        lines.extend("  " + name for name in names)
        lines.append("")
        lines.append("get_method: " + ("есть" if callable(getattr(hook_utils, "get_method", None)) else "НЕТ"))
        lines.append("find_class: " + ("есть" if callable(getattr(hook_utils, "find_class", None)) else "НЕТ"))
    except Exception as exc:
        lines.append("hook_utils: ошибка импорта: " + repr(exc))

    try:
        import base_plugin
        lines.append("")
        lines.append("base_plugin:")
        lines.extend("  " + name for name in sorted(name for name in dir(base_plugin) if not name.startswith("_")))
        lines.append("BasePlugin.hook_method: " + ("есть" if callable(getattr(base_plugin.BasePlugin, "hook_method", None)) else "НЕТ"))
        lines.append("MethodHook: " + ("есть" if hasattr(base_plugin, "MethodHook") else "НЕТ"))
    except Exception as exc:
        lines.append("base_plugin: ошибка проверки: " + repr(exc))

    try:
        from hook_utils import find_class
        dialogs = find_class("org.telegram.ui.DialogsActivity")
        lines.append("")
        lines.append("DialogsActivity: " + ("найден" if dialogs is not None else "не найден"))
    except Exception as exc:
        lines.append("")
        lines.append("DialogsActivity: проверка недоступна: " + repr(exc))

    return "\n".join(lines)


def _copy_report(report):
    try:
        from android_utils import copy_to_clipboard
        copy_to_clipboard(report)
    except Exception as exc:
        # Keep the plugin usable even if this AyuGram build lacks the clipboard helper.
        try:
            from android_utils import log
            log("AyuGram Ultimate: не удалось скопировать отчёт: " + repr(exc))
        except Exception:
            pass


class AyuGramUltimatePlugin(BasePlugin):
    """Проверка API AyuGram с копированием полного отчёта."""

    def on_plugin_load(self):
        self._runtime_report = _inspect_runtime()
        self.logger.info("AyuGram Ultimate 0.4.0: проверка runtime завершена")
        self.logger.info(self._runtime_report)

    def on_plugin_unload(self):
        self.logger.info("AyuGram Ultimate выгружен")

    def create_settings(self) -> List[Any]:
        report = getattr(self, "_runtime_report", "Проверка ещё не запускалась.")
        return [
            Header(text="AyuGram Ultimate"),
            Text(
                text="Отчёт о доступном API",
                subtext="Нажми на строку ниже, чтобы скопировать весь отчёт целиком. Он не обрезается размером экрана.",
                icon="msg_info",
            ),
            Text(
                text="СКОПИРОВАТЬ ПОЛНЫЙ ОТЧЁТ",
                subtext="Нажми сюда — текст попадёт в буфер обмена.",
                icon="msg_copy",
                accent=True,
                on_click=lambda _view: _copy_report(report),
            ),
            Divider(text="Содержимое отчёта"),
            Text(
                text="Отчёт сформирован. Для копирования нажми верхнюю строку.",
                subtext="Здесь показана краткая подсказка; полный список находится в буфере обмена после нажатия.",
                icon="msg_settings",
            ),
        ]
