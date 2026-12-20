# AyuGram Ultimate — iOS Edition

An iOS-inspired interface customization plugin for AyuGram on Android.

> **Current status: 0.2.1 — compatibility recovery.** The previous build failed during import because the user's AyuGram runtime did not export `hook_utils.get_method`. This build removes that unsupported import and temporarily disables UI hooks. It is intended to verify that the plugin can load and display its settings page.

## Target

- Client: **AyuGram Android 13.1.1**
- Android: Android 14+
- Root: not required
- Required app variant: **Full** (includes plugin support)
- Installable file: **`ayugram_ultimate.plugin`**
- Plugin ID: `ayugram_ultimate`
- App compatibility metadata: `>=13.1.1`
- SDK compatibility metadata: `>=1.4.4.3`

## Installation

1. Enable the plugin engine in AyuGram's Plugins preferences.
2. Enable Developer Mode in the plugin information screen if the build requires it.
3. Download `ayugram_ultimate.plugin`.
4. Send it to Saved Messages as a file/document.
5. Open the attachment and follow the plugin installation prompt.
6. Enable **AyuGram Ultimate — iOS Edition** in the Plugins section.

The exact file-opening handoff can differ by AyuGram build. If the attachment opens as text, the file has not been installed.

## 0.2.1 changes

- Removed `from hook_utils import get_method`, which caused the reported ImportError on the user's runtime.
- Removed the dependent hook class and method invocation.
- Kept the settings page and plugin lifecycle.
- Synchronized `ayugram_ultimate.plugin` and `ayugram_ultimate.py`.

**Important:** this is a compatibility recovery build, not an active visual redesign. The chat-list styling hook is disabled until the exact reflection API exported by the user's AyuGram build is confirmed. The next verification is whether 0.2.1 loads and opens its settings page without an exception.

## Development plan

1. Confirm plugin import and settings page on AyuGram 13.1.1 Full.
2. Identify the actual reflection/hooking API exposed by that runtime.
3. Reintroduce one reversible chat-list hook and verify it on-device.
4. Refine chat list, chat screen, navigation, settings and profile.
5. Add light/dark palettes, accessibility, performance and regression tests.

## References

- [AyuGram Android](https://docs.ayugram.one/android/)
- [AyuGram release channel](https://t.me/s/AyuGramReleases)
- [AyuGram FAQ — plugins](https://t.me/AyuGramFAQ?before=33)
- [exteraGram plugin SDK](https://plugins.exteragram.app/docs)
- [Hook utilities](https://plugins.exteragram.app/docs/hook-utils)
- [Xposed method hooking](https://plugins.exteragram.app/docs/xposed-hooking)

## License

The plugin source in this repository is intended to be distributed under the MIT License. This project is independent and is not affiliated with AyuGram, exteraGram or Telegram.
