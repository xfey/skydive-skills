---
name: macos-shortcuts-filter-files
title: "Filter Files by metadata, sort order and limit"
description: "Narrow an existing file list and keep the newest or largest matches."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Filter Files", "Add Filter", "Sort by", "Limit"]
sources:
  - title: "Intro to Find and Filter actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/intro-to-find-and-filter-actions-apd3c845e881/7.0/mac/26"
  - title: "Add filter parameters · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/add-filter-parameters-apdbdab3433f/7.0/mac/26"
---

# Filter Files by metadata, sort order and limit

Narrow an existing file list and keep the newest or largest matches.

1. Place **Filter Files** after **Get Contents of Folder** or set its input to a Finder selection. The search scope is the supplied collection.

2. Click **Add Filter** and edit each part of the row. Choose **File Extension**, equality and `pdf` without the leading dot.

3. Add a second rule to reveal **All** and **Any**. Use **Any** for alternate extensions and **All** for an extension plus a size threshold.

![Add Filter — Extension = pdf → Sort by — Date Modified ↓ → Limit — First 3](./assets/diagram.svg)

4. Set **Sort by** to the modification date and **Order** to newest first. To rank by size choose file size and reverse the order as needed.

5. Turn on **Limit** and set the maximum item count after sorting. Control-click the count arrows to substitute a variable for a fixed number.
