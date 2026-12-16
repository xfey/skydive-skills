---
name: macos-finder-drag-alias
title: "Duplicate, force a transfer or make an alias"
description: "Override the default drag across volumes or create a reference that opens the original."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Duplicate", "Make Alias", "Show Original"]
sources:
  - title: "Organize files in folders · Apple Support"
    url: "https://support.apple.com/guide/mac-help/organize-files-with-folders-mh26885/26/mac/26"
  - title: "Create and remove aliases · Apple Support"
    url: "https://support.apple.com/guide/mac-help/create-and-remove-aliases-on-mac-mchlp1046/mac"
  - title: "Mac keyboard shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/102650"
---

# Duplicate, force a transfer or make an alias

Override the default drag across volumes or create a reference that opens the original.

1. `File > Duplicate` (`⌘D`) creates a separately editable copy beside the original. To choose the destination as you copy, drag with `⌥`.

2. For ordinary writable folders, dragging within a volume moves an item. Dragging between volumes copies it. Two volumes on the same physical drive still count as separate.

3. Hold `⌥` until drop to force a copy and look for the green plus. To move across volumes, hold `⌘` through the drop. The source must allow removal.

![⌥ + drag → Independent copy · ⌘ + drag → Move across disks · ⌥⌘ + drag → Alias to original](./assets/diagram.svg)

4. `⌥⌘`-drag creates an alias at the destination. Alternatively, `File > Make Alias` creates one locally. Use `⌃⌘A` where shown beside the command.

5. Select the alias and press `⌘R` to reveal the original. Opening through the alias edits the original, so a disconnected source disk can make the alias unusable.

6. Deleting an alias leaves the original intact. For an independently usable version on a different Mac, copy the original file itself.
