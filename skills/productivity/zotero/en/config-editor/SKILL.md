---
name: zotero-config-editor
title: "Config Editor values and reversible Reader tweaks"
description: "Find hidden preferences by full key, change tool persistence and restore a default without resetting the profile."
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Config Editor", "autoDisableTool", "Preferences"]
sources:
  - title: "Zotero · Zotero Settings"
    url: "https://www.zotero.org/support/preferences"
  - title: "Zotero · Hidden Preferences"
    url: "https://www.zotero.org/support/preferences/hidden_preferences"
  - title: "Zotero · Advanced"
    url: "https://www.zotero.org/support/preferences/advanced"
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
---

# Config Editor values and reversible Reader tweaks

Press `⌘,` (`Ctrl+,`) or open **Zotero > Settings…** (**Edit > Settings…** on Windows/Linux), then **Advanced > Config Editor**. Acknowledge the advanced-settings warning if shown.

1. Search for `extensions.zotero.reader.autoDisableTool.` to narrow the list to the existing `note`, `text` and `image` keys. Record the previous value before making a change.

2. Toggle `extensions.zotero.reader.autoDisableTool.image` from `true` to `false` to keep **Select Area** active after a rectangle. The other two switches affect sticky notes and text boxes independently.

![.note → Sticky note · .text → Text box · .image → Area selection](./assets/config-editor.svg)

3. Boolean values toggle directly. Numbers and strings use the edit control and confirmation. For example, `extensions.zotero.annotations.noteTemplates.highlight` expects an HTML string.

4. Reopen the reader to pick up initialization settings. Use the reset arrow on the changed row for its default, or reenter the recorded value to retain an earlier customization.
