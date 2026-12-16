---
name: obsidian-unique-notes
title: "Unique note timestamps and Zettelkasten prefixes"
description: "Choose timestamp precision, resolve duplicate names and supply a dedicated note template."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Unique note creator", "Unique prefix format", "Create new unique note", "Zettelkasten"]
sources:
  - title: "Obsidian Help · Unique note creator"
    url: "https://help.obsidian.md/plugins/unique-note"
  - title: "Obsidian Help · Templates"
    url: "https://help.obsidian.md/plugins/templates"
---

# Unique note timestamps and Zettelkasten prefixes

**Unique note creator** allocates a new time-based filename on every invocation, including repeated calls within a minute.

1. Enable `Settings > Core plugins > Unique note creator`. Open the plugin settings and point **New file location** to the destination folder.

2. Set **Unique prefix format** to `YYYYMMDDHHmm` for year through minute. Add `ss` for seconds. Fixed-width fields keep alphabetical sorting chronological.

![Timestamp precision and collision handling](./assets/unique-notes.svg)

3. Run **Create new unique note** with `⌘P` (`Ctrl+P`). If the proposed filename exists, the plugin looks for the next available timestamp. The resulting ID may differ from the exact creation time.

4. Point **Template file location** at one Markdown note to seed new files. Leave it empty for blank notes. Retain the generated prefix when adding a descriptive suffix.
