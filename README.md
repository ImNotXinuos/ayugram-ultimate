# AyuGram Ultimate — iOS Edition

An iOS-inspired interface customization plugin for AyuGram on Android.

> **Current status: 0.1.0 — plugin foundation.** This first commit provides a loadable plugin entry point and persistent appearance preferences. It does **not** yet restyle Telegram screens. Visual hooks will be added only after their target classes and methods are verified against the supported AyuGram build.

## Goals

- iOS-inspired chat list and search
- iOS-style chat header, message bubbles, reactions and date separators
- Bottom navigation and grouped settings
- Profile and context-menu styling
- Light, dark and automatic appearance
- Rounded and translucent surfaces
- Smooth, restrained transitions

The goal is to preserve Telegram/AyuGram functionality and account data while changing presentation.

## Compatibility

The exteraGram plugin documentation describes Python plugins and Xposed-style hooks, and the AyuGram FAQ confirms plugin support for AyuGram. The documented SDK baseline is exteraGram/AyuGram **12.5.1+** with SDK **1.4.4.3+**. Actual compatibility must still be confirmed on the exact AyuGram build installed on the test device.

- Android target: Android 14+
- Root: not required
- Plugin file: `ayugram_ultimate.py`
- Plugin ID: `ayugram_ultimate`

## Install for testing

1. Use an AyuGram build that includes the Python plugin engine and meets the documented baseline.
2. Open **exteraGram Preferences → Plugins**, enable the plugin engine and developer mode.
3. Place `ayugram_ultimate.py` in the app's plugin directory using the plugin manager/import flow supported by your build.
4. Enable **AyuGram Ultimate — iOS Edition** and open its settings.

The exact plugin import path and menu labels can differ by app build. Do not copy files into another app's private directory or use ADB paths from exteraGram as if they were guaranteed to match AyuGram.

## Development plan

1. **Foundation (0.1.0):** metadata, settings page, persisted appearance preferences.
2. **Runtime compatibility:** verify package/build version, activity lifecycle and Telegram UI class signatures on the target AyuGram build.
3. **Chat list:** measured, reversible hooks for row spacing, separators, avatar treatment and search.
4. **Chat screen:** header, bubbles, reactions, composer and date separators.
5. **Navigation/settings/profile:** section-by-section UI work.
6. **Polish:** light/dark palettes, accessibility, performance and regression tests.

## Safety and stability

- No global view replacement without a verified target and rollback path.
- Hooks must fail closed when a class or method is unavailable.
- Keep network access out of the rendering path.
- Never alter messages, contacts, account state or local Telegram databases.

## References

- [AyuGram for Android](https://docs.ayugram.one/android/)
- [AyuGram FAQ — plugins](https://t.me/s/AyuGramFAQ?before=33)
- [exteraGram plugin SDK documentation](https://plugins.exteragram.app/docs)
- [Plugin setup](https://plugins.exteragram.app/docs/setup)
- [Xposed method hooking](https://plugins.exteragram.app/docs/xposed-hooking)

## License

The plugin source in this repository is intended to be distributed under the MIT License. This project is independent and is not affiliated with AyuGram, exteraGram or Telegram.
