---
name: macos-finder-info-inspector
title: "Get Info, Summary Info and live Inspector"
description: "Compare fixed item windows with one combined total or a panel that follows selection."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Get Info", "Get Summary Info", "Show Inspector"]
sources:
  - title: "Get file, folder, and disk information · Apple Support"
    url: "https://support.apple.com/guide/mac-help/get-file-folder-and-disk-information-on-mac-mchlp1774/mac"
  - title: "Mac keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/102650"
---

# Get Info, Summary Info and live Inspector

Compare fixed item windows with one combined total or a panel that follows selection.

1. `File > Get Info` (`⌘I`) anchors an Info window to the selected item. Expand **General** to compare Kind, Size and Where.

2. For a small selection `⌘I` normally opens separate windows. For many items Finder can switch to a combined view automatically.

3. To request one total explicitly, select multiple items and hold `⌃` while choosing `File > Get Summary Info` (`⌃⌘I`). Wait for folder sizes to finish calculating.

![⌘I → A   │   B   │   C · ⌃⌘I → A + B + C   →   one total · ⌥⌘I → A   →   B   →   C](./assets/diagram.svg)

4. Hold `⌥` in **File** for **Show Inspector** (`⌥⌘I`). Leave the floating panel open, return to the file list and use the arrow keys to inspect successive items.

5. The Inspector follows the current selection. Extend it with `⇧` to inspect a range together. Check the selection count before changing a shared attribute.

6. Keep a fixed `⌘I` window open beside the Inspector to compare each new selection against the same reference item.
