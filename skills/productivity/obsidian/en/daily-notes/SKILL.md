---
name: obsidian-daily-notes
title: "Daily note paths, templates and startup behavior"
description: "Generate dated subfolders, initialize new entries and reopen the current day at launch."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Daily notes", "Date format", "Template file location", "Default file to open"]
sources:
  - title: "Obsidian Help · Daily notes"
    url: "https://help.obsidian.md/plugins/daily-notes"
  - title: "Obsidian Help · Settings"
    url: "https://help.obsidian.md/settings"
  - title: "Obsidian Help · Properties"
    url: "https://help.obsidian.md/properties"
  - title: "Obsidian desktop UI strings"
    url: "https://github.com/obsidianmd/obsidian-translations/blob/master/translations/en.txt"
---

# Daily note paths, templates and startup behavior

The date format determines which file counts as today’s note. Running the command again reopens the same path.

1. Enable `Settings > Core plugins > Daily notes`. In `Settings > Daily notes` choose **New file location** as the parent folder and set **Date format**. The default filename is `YYYY-MM-DD`.

2. Use `YYYY/MM/YYYY-MM-DD` to create year and month subfolders. Each slash starts another path component. **Template file location** points to a Markdown file copied on creation.

![How one date becomes a nested path](./assets/daily-notes.svg)

3. Press `⌘P` (`Ctrl+P`) for **Open today's daily note**. Use **Open previous daily note** and **Open next daily note** to traverse existing entries. A date property can link directly to that day.

4. For startup in current builds choose `Settings > Files and links > Default file to open > Daily note`. Older builds place a startup toggle in the plugin’s own settings.
