---
name: macos-finder-open-save
title: "Path shortcuts in Open and Save dialogs"
description: "Redirect a standard file panel to an existing Finder location while keeping the pending filename."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Go to Folder", "Desktop", "Hidden files", "Save dialog"]
sources:
  - title: "Go directly to a specific folder · Apple Support"
    url: "https://support.apple.com/guide/mac-help/go-directly-to-a-specific-folder-on-mac-mchlp1236/mac"
  - title: "Mac keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/102650"
---

# Path shortcuts in Open and Save dialogs

Redirect a standard file panel to an existing Finder location while keeping the pending filename.

1. With a standard `File > Open` or `File > Save` panel active, press `⇧⌘G`. Enter `~/Downloads/` or an absolute folder path and press Return.

2. In Save, expand the panel beside the filename first if you need to see the browser and sidebar. Check the destination separately from **Save As**.

3. Drag a folder from Finder into the panel’s file list to jump there. Drop in the browser area to avoid inserting text into the name field.

![⇧⌘G → Paste a directory · ⇧⌘D → Desktop · ⇧⌘. → Show hidden entries](./assets/diagram.svg)

4. `⇧⌘D` jumps to Desktop. Many standard Open and Save panels also accept `⌘D` for Desktop. In a Finder window `⌘D` duplicates the selection.

5. Press `⇧⌘.` to reveal hidden entries and repeat to hide them. An app’s file-type filter can still dim incompatible files.

6. Custom import panels can intercept shortcuts. Use the location menu or sidebar if they do. A save confirmation alert is a different context where `⌘D` may discard changes.
