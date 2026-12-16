---
name: macos-finder-move-here
title: "Move copied items with Option-Paste"
description: "Choose at the destination whether the clipboard selection should move or become a second copy."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Move Item Here", "Copy", "Paste Item"]
sources:
  - title: "Mac keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/102650"
  - title: "Organize files in folders · Apple Support"
    url: "https://support.apple.com/guide/mac-help/organize-files-with-folders-mh26885/26/mac/26"
---

# Move copied items with Option-Paste

Choose at the destination whether the clipboard selection should move or become a second copy.

1. Select files or folders and choose `Edit > Copy` (`⌘C`). Finder leaves the originals in place while you navigate. `⌘X` applies to editable text here.

2. Open the destination folder in a Finder tab. Click the file area if the search or filename field still has focus.

3. Hold `⌥` while opening **Edit**. **Paste Item** changes to **Move Item Here** (`⌥⌘V`). The wording reflects the number of copied items.

![⌘C → Source A   │   Destination — · ⌘V → Source A   │   Destination A · ⌥⌘V → Source —   │   Destination A](./assets/diagram.svg)

4. Use `⌘V` for independent copies or `⌥⌘V` for a move. After a successful move the originals disappear from the source folder.

5. Across volumes the transfer needs space at the destination and permission to remove the source. Wait for the transfer to finish before ejecting either disk.

6. If the menu offers only text paste, copy the Finder selection again. `⌥⌘C` places pathname text on the clipboard and cannot start a move.
