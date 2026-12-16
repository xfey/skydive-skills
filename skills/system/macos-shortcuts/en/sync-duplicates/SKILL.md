---
name: macos-shortcuts-sync-duplicates
title: "Duplicate a shortcut and control iCloud Sync"
description: "Keep an editable variant and understand which library changes reach other devices."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Duplicate", "Rename", "iCloud Sync"]
sources:
  - title: "Duplicate shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/duplicate-shortcuts-apdf927f44fb/7.0/mac/26"
  - title: "Sync shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/sync-shortcuts-apdb3a4240b0/7.0/mac/26"
  - title: "Rename shortcuts · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/rename-shortcuts-apdd06d1acc9/mac"
---

# Duplicate a shortcut and control iCloud Sync

Keep an editable variant and understand which library changes reach other devices.

1. Select a tile in the library and choose `Edit > Duplicate` (`⌘D`). The duplicate has its own action stack.

2. Select the new tile and choose `File > Rename`. Give each variant a distinct name for Spotlight and **Run Shortcut**.

3. Open `Shortcuts > Settings > General` and enable **iCloud Sync** on devices using the same Apple Account.

![Duplicate — ⌘D · Rename — File › Rename · iCloud Sync — Edits + order](./assets/diagram.svg)

4. Additions, edits, deletions and shortcut order propagate. Deleting a synced original also removes it from the other libraries.

5. Open the copy on its target device to inspect action availability. Mac-only steps such as **Run AppleScript** remain Mac-specific after sync.
