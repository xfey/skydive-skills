---
name: macos-shortcuts-quick-actions
title: "Finder Quick Actions and the Services menu"
description: "Expose a shortcut to selected files, folders or text in other apps."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Use as Quick Action", "Finder", "Services Menu", "Shortcut Input"]
sources:
  - title: "Run a shortcut from another app · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/launch-a-shortcut-from-another-app-apd163eb9f95/7.0/mac/26"
  - title: "Input types · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/input-types-apd7644168e1/7.0/mac/26"
  - title: "Limit the input for a shortcut · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/limit-the-input-for-a-shortcut-apd8195f96d6/7.0/mac/26"
---

# Finder Quick Actions and the Services menu

Expose a shortcut to selected files, folders or text in other apps.

1. Double-click the shortcut, open the info button and select `Details > Use as Quick Action`. A receive action appears at the top.

2. Enable **Finder**. If dimmed, click **Any** in the receive action and include **Files** or **Folders**. A folder itself counts as one item.

3. Control-click the selection in Finder and choose `Quick Actions > [shortcut]`. The Preview pane can surface the same action.

![Details — Use as Quick Action → Finder — Files + Folders → Shortcut Input — Selected items](./assets/diagram.svg)

4. Enable **Services Menu** to use `Finder > Services` or the active app’s **Services** submenu. Accept **Text** for selected text in a document.

5. For a missing entry, check Finder under `System Settings > General > Login Items & Extensions` or check `Keyboard > Keyboard Shortcuts > Services` for a disabled service.
