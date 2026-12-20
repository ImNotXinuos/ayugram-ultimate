# AyuGram Ultimate — iOS Edition

An iOS-inspired interface customization plugin for AyuGram on Android.

> **Current status: 0.1.1 — compatibility foundation.** The plugin metadata now targets AyuGram 13.1.1+ and the exteraGram plugin SDK baseline. This release is still a settings/plugin shell; it does **not** yet restyle Telegram screens.

## Target device

- Client: **AyuGram Android 13.1.1**
- Android: Android 14+
- Root: not required
- Required app variant: **Full** (includes plugin support); Lite does not include the plugin engine
- Plugin file: `ayugram_ultimate.py`
- Plugin ID: `ayugram_ultimate`
- App compatibility metadata: `>=13.1.1`
- SDK compatibility metadata: `>=1.4.4.3`

AyuGram 13.1.1 is based on exteraGram 13.1.1. The AyuGram release channel states that the Full build includes plugin support, while Lite does not.

## Goals

- iOS 26-inspired chat list and search
- iOS-style chat header, message bubbles, reactions and date separators
- Bottom navigation and grouped settings
- Profile and context-menu styling
- Light, dark and automatic appearance
- Rounded and translucent surfaces
- Smooth, restrained transitions

The goal is to preserve Telegram/AyuGram functionality and account data while changing presentation.

## Install for testing

1. Confirm that the installed AyuGram is the **Full** build based on 13.1.1. The Lite build cannot load plugins.
2. In AyuGram, open **Preferences → Plugins** and enable the plugin engine.
3. Enable developer mode in the plugin information/settings screen if the build requires it.
4. Import `ayugram_ultimate.py` through the plugin manager or the import flow exposed by your build.
5. Enable **AyuGram Ultimate — iOS Edition**.

Do not copy the file into a guessed private app directory: package names and import paths can differ between forks/builds.

## Development plan

1. **Compatibility foundation (0.1.1):** plugin metadata, settings page and target version.
2. **Runtime verification:** inspect the actual 13.1.1 UI classes/method signatures and confirm the plugin engine on-device.
3. **Chat list:** reversible hooks for row spacing, separators, avatar treatment and search.
4. **Chat screen:** header, bubbles, reactions, composer and date separators.
5. **Navigation/settings/profile:** section-by-section UI work.
6. **Polish:** light/dark palettes, accessibility, performance and regression tests.

## Stability rules

- No global view replacement without a verified target and rollback path.
- Hooks must fail closed when a class or method is unavailable.
- Keep network access out of the rendering path.
- Never alter messages, contacts, account state or local Telegram databases.

## References

- [AyuGram Android](https://docs.ayugram.one/android/)
- [AyuGram release channel](https://t.me/s/AyuGramReleases)
- [AyuGram FAQ — plugins](https://t.me/s/AyuGramFAQ?before=33)
- [exteraGram plugin SDK](https://plugins.exteragram.app/docs)
- [Plugin setup](https://plugins.exteragram.app/docs/setup)
- [Xposed method hooking](https://plugins.exteragram.app/docs/xposed-hooking)

## License

The plugin source in this repository is intended to be distributed under the MIT License. This project is independent and is not affiliated with AyuGram, exteraGram or Telegram.
