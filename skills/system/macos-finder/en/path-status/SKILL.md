---
name: macos-finder-path-status
title: "Path Bar, Status Bar and Copy as Pathname"
description: "Locate a search hit, copy its full path as text and read the available disk space."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Show Path Bar", "Copy as Pathname", "Show Status Bar"]
sources:
  - title: "Get file, folder, and disk information · Apple Support"
    url: "https://support.apple.com/guide/mac-help/get-file-folder-and-disk-information-on-mac-mchlp1774/mac"
  - title: "Mac keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/102650"
---

# Path Bar, Status Bar and Copy as Pathname

Locate a search hit, copy its full path as text and read the available disk space.

1. `View > Show Path Bar` (`⌥⌘P`) displays the selected item’s enclosing folders near the window bottom. Hold `⌥` for a temporary look when the bar is hidden.

2. Select a result in a search or Smart Folder to see its actual location. Double-click an ancestor in the bar to open that level.

3. To copy just the parent’s path, Control-click that segment and choose **Copy “folder” as Pathname**.

![⌥⌘P → Home › Documents › A.pdf · ⌥⌘C → /Users/lee/Documents/A.pdf · ⌘/ → 1 of 24 selected · 18 GB available](./assets/diagram.svg)

4. For the selected item itself, hold `⌥` in **Edit** and choose **Copy “item” as Pathname** (`⌥⌘C`). A file path includes the filename.

5. Paste with `⌘V` into a text field, or paste a folder path into `⇧⌘G`. For a file transfer, start with ordinary `⌘C` instead.

6. `View > Show Status Bar` (`⌘/`) shows counts and available disk space. Select several items to see the selection count. Use `⌃⌘I` for their combined size.
