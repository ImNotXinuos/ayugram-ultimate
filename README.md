# AyuGram Ultimate — iOS Edition

An iOS-inspired interface customization plugin for AyuGram on Android.

> **Current status: 0.2.0 — experimental chat-list prototype.** The plugin attempts a reversible 8 dp horizontal inset on detected Telegram `RecyclerListView` instances inside `DialogsActivity`. This has not yet been verified on a physical AyuGram device and is not a complete iOS chat-list redesign.

## Target

- Client: **AyuGram Android 13.1.1**
- Android: Android 14+
- Root: not required
- Required app variant: **Full** (includes plugin support); Lite does not include the plugin engine
- Installable file: **`ayugram_ultimate.plugin`**
- Plugin ID: `ayugram_ultimate`
- App compatibility metadata: `>=13.1.1`
- SDK compatibility metadata: `>=1.4.4.3`

AyuGram 13.1.1 is based on exteraGram 13.1.1. The AyuGram release channel states that the Full build includes plugin support, while Lite does not.

## Installation on Android

There is no need to look for an “Import” button inside the plugin settings screen. Use the plugin file handoff flow:

1. In AyuGram, open **Preferences → Plugins** and enable the plugin engine.
2. Open the plugins information/settings screen and enable **Developer mode** if the build asks for it.
3. Download `ayugram_ultimate.plugin` to your phone.
4. In Telegram/AyuGram, send that file to **Saved Messages** as a file/document (do not paste its contents as text).
5. Open the uploaded `.plugin` attachment from Saved Messages.
6. On the plugin installation screen, tap **Install**, then choose **Enable after installation**.
7. Open the Plugins section and confirm that **AyuGram Ultimate — iOS Edition** is enabled.

If tapping the attachment only opens a text preview, use the attachment menu to open it with AyuGram, or download it first and open it from the file manager. The exact wording of the Android chooser can differ by device.

## What the current prototype does

- Hooks `org.telegram.ui.DialogsActivity.onResume` through the exteraGram-compatible Python SDK.
- Looks for `RecyclerListView` instances in the dialogs view tree.
- Applies an 8 dp minimum horizontal inset.
- Stores original padding and attempts to restore it when the plugin unloads.
- Fails closed if the target method or view is unavailable.

**Important:** this hook is experimental. It may not identify the correct list on every AyuGram build, and the visual effect has not been verified on the user's device. Disable the plugin if anything behaves unexpectedly.

## Development plan

1. Compatibility foundation and settings.
2. Chat-list spacing prototype.
3. On-device verification of the exact AyuGram 13.1.1 build.
4. Refine row spacing, separators, avatar treatment and search.
5. Chat screen: header, bubbles, reactions, composer and date separators.
6. Navigation, settings and profile.
7. Light/dark palettes, accessibility, performance and regression tests.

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
- [SDK setup](https://plugins.exteragram.app/docs/setup)
- [Xposed method hooking](https://plugins.exteragram.app/docs/xposed-hooking)

## License

The plugin source in this repository is intended to be distributed under the MIT License. This project is independent and is not affiliated with AyuGram, exteraGram or Telegram.
