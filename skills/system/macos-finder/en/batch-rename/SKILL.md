---
name: macos-finder-batch-rename
title: "Batch Rename patterns and counters"
description: "Replace matching text, attach a prefix or suffix, or generate indexed names in one pass."
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Replace Text", "Add Text", "Format", "Counter"]
sources:
  - title: "Rename files, folders, and disks · Apple Support"
    url: "https://support.apple.com/guide/mac-help/rename-files-folders-and-disks-on-mac-mchlp1144/26/mac/26"
  - title: "Show or hide filename extensions · Apple Support"
    url: "https://support.apple.com/guide/mac-help/show-or-hide-filename-extensions-on-mac-mchlp2304/26/mac/26"
---

# Batch Rename patterns and counters

Replace matching text, attach a prefix or suffix, or generate indexed names in one pass.

1. Select multiple items, Control-click one and choose **Rename**. Use the pop-up in **Rename Finder Items** to switch modes. Return alone edits a single name.

2. **Replace Text** changes the **Find** string to **Replace with** wherever matched. An empty replacement removes the matching fragment.

3. **Add Text** inserts the same string before or after each current name. Include a space or underscore in the text if you want a separator.

![Replace Text → IMG_7 → RAW_7 · Add Text → IMG_7 → IMG_7_web · Name and Counter → IMG_7 → Scan_00007](./assets/diagram.svg)

4. **Format** replaces the base name. Supply **Custom Format**, then choose **Name and Index**, **Name and Counter** or **Name and Date**.

5. Set **Where** to place the variable before or after the name. For numbers use **Start numbers at**. Starting at 7 gives index `7` or padded counter `00007`.

6. Check the example before clicking **Rename**. For mixed formats, turn on `Finder > Settings > Advanced > Show all filename extensions` to spot unintended extension changes.
