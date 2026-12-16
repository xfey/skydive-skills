---
name: macos-finder-merge-folders
title: "Merge or replace same-name folders"
description: "Recognize when Finder can combine unique contents and when a name conflict requires a decision."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Merge", "Replace", "Option-drag"]
sources:
  - title: "Organize files in folders · Apple Support"
    url: "https://support.apple.com/guide/mac-help/organize-files-with-folders-mh26885/26/mac/26"
  - title: "Drag and drop items · Apple Support"
    url: "https://support.apple.com/guide/mac-help/drag-and-drop-items-mh35852/mac"
---

# Merge or replace same-name folders

Recognize when Finder can combine unique contents and when a name conflict requires a decision.

1. In Finder, hold `⌥` and drag a folder into the **parent** containing another folder of the same name. Drop beside the existing folder.

2. Dropping onto the existing folder itself requests a nested copy. Use a blank area in its parent or open that parent in a second tab.

3. Choose **Merge** if offered. The destination combines items unique to either side. The diagram assumes both copies of B are identical.

![Source / Destination → A + B    │    B + C · Merge → A + B + C · Replace → A + B](./assets/diagram.svg)

4. **Replace** substitutes the incoming folder for the existing one. Destination-only C can disappear even though the source never contained C.

5. Finder offers Merge only when at least one folder has unique items. Different versions of identically named files can leave only **Stop** and **Replace**.

6. To retain both versions, choose **Stop**, compare the conflicting files with Space, rename one with Return and retry the copy.
