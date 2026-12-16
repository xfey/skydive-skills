---
name: obsidian-templates
title: "Template insertion and date or time variables"
description: "Set the templates folder, expand variables at the cursor and merge template properties into a note."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Templates", "Insert template", "Date format", "Time format"]
sources:
  - title: "Obsidian Help · Templates"
    url: "https://help.obsidian.md/plugins/templates"
  - title: "Obsidian Help · Properties"
    url: "https://help.obsidian.md/properties"
---

# Template insertion and date or time variables

**Templates** inserts a copy of a Markdown file at the caret. Later template changes affect future insertions.

1. Enable `Settings > Core plugins > Templates`. Under `Settings > Templates > Template folder location` choose a folder within the vault. Save each reusable fragment there as a note.

2. In the destination press `⌘P` (`Ctrl+P`), run **Insert template** and select a file. `{{title}}` resolves to the active note’s name. `{{date}}` and `{{time}}` use the insertion time.

![Variables resolved on insertion](./assets/templates.svg)

3. Set **Date format** and **Time format** globally for this plugin or override once with `{{date:YYYY/MM/DD}}` and `{{time:HH:mm:ss}}`. `MM` denotes month and `mm` minutes.

4. Template properties merge with existing properties. Quote YAML placeholders such as `created: "{{date}}"` or edit the template in Source mode to preserve the braces.
