---
name: macos-finder-delete-immediately
title: "Delete Immediately, Put Back and Empty Trash"
description: "Choose the deletion scope and identify when a file can still be restored from Trash."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Delete Immediately", "Put Back", "Empty Trash"]
sources:
  - title: "Delete files and folders · Apple Support"
    url: "https://support.apple.com/guide/mac-help/delete-files-and-folders-on-mac-mchlp1093/mac"
  - title: "Mac keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/102650"
---

# Delete Immediately, Put Back and Empty Trash

Choose the deletion scope and identify when a file can still be restored from Trash.

1. `File > Move to Trash` (`⌘⌫`) moves the selection to Trash where supported. A warning about immediate deletion on a remote volume means there is no local recovery step.

2. In Trash, select the item and choose `File > Put Back` (`⌘⌫`) to restore its location. Drag it out to recover it somewhere else.

3. Outside Trash, hold `⌥` in **File** and choose **Delete Immediately** (`⌥⌘⌫`). Confirm **Delete** to bypass Trash for just the selection.

![⌘⌫ → Selection → Trash · ⌥⌘⌫ → Erase selection directly · ⇧⌘⌫ → Empty all Trash items](./assets/diagram.svg)

4. Inside Trash, Control-click an item and choose **Delete Immediately** to purge it while keeping other discarded items.

5. `Finder > Empty Trash` (`⇧⌘⌫`) clears the entire Trash. Adding `⌥` skips the confirmation for that entire operation.

6. `Finder > Settings > Advanced > Remove items from the Trash after 30 days` removes each item 30 days after it enters Trash. Deleting from iCloud Drive also affects other synced devices.
