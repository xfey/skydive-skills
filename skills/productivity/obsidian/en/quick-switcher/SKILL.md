---
name: obsidian-quick-switcher
title: "Quick switcher destinations and note creation"
description: "Resolve names and aliases, open matches beside the editor or create the exact typed name."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Quick switcher", "Alias", "New tab"]
sources:
  - title: "Obsidian Help · Quick switcher"
    url: "https://help.obsidian.md/plugins/quick-switcher"
  - title: "Obsidian Help · Aliases"
    url: "https://help.obsidian.md/aliases"
  - title: "Obsidian Help · Tabs"
    url: "https://help.obsidian.md/tabs"
  - title: "Obsidian desktop UI strings"
    url: "https://github.com/obsidianmd/obsidian-translations/blob/master/translations/en.txt"
---

# Quick switcher destinations and note creation

**Quick switcher** matches letters in order, even when you skip letters. An empty query lists recently opened files.

1. Enable `Settings > Core plugins > Quick switcher`. Press `⌘O` (`Ctrl+O`), type a name or alias and use ↑/↓ to select a row. Check its folder for duplicate names.

2. `Enter` opens the match in place. `⌘Enter` (`Ctrl+Enter`) opens a new tab. For a split, use `⌥⌘Enter` (`Ctrl+Alt+Enter`) when the footer shows **to open to the right**.

![Where the selected match opens](./assets/quick-switcher.svg)

3. When there is no match, `Enter` creates the typed name. With similar matches, `Shift+Enter` requests the exact new name instead of accepting the highlighted row.

4. For a specific destination type `folder/name`. Otherwise check `Settings > Files and links > Default location for new notes` for the default folder.
