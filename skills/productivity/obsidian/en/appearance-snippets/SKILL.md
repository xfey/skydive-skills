---
name: obsidian-appearance-snippets
title: "Themes, CSS snippets and per-note classes"
description: "Switch themes, reload local stylesheets and restrict a rule to notes with a matching cssclasses value."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Appearance", "Themes", "CSS snippets", "cssclasses"]
sources:
  - title: "Obsidian Help · Themes"
    url: "https://help.obsidian.md/themes"
  - title: "Obsidian Help · CSS snippets"
    url: "https://help.obsidian.md/snippets"
  - title: "Obsidian Help · Properties"
    url: "https://help.obsidian.md/properties"
---

# Themes, CSS snippets and per-note classes

The active theme styles the vault. Enabled snippets can target either the interface or selected notes.

1. Open `Settings > Appearance` for **Base color scheme** and **Accent color**. Under `Themes > Manage` select a theme and **Install and use**.

2. In **CSS snippets** click **Open snippets folder**. Save a plain `.css` file under the default `.obsidian/snippets/` directory. Add `.compact { --p-spacing: 0.5rem; }`.

![Matching a note class to a CSS selector](./assets/appearance-snippets.svg)

3. Click **Reload snippets**, then enable the file’s toggle. Further saves to an enabled snippet apply automatically. Toggle the file off to remove its rules.

4. In the target note use `⌘;` (`Ctrl+;`) and set `cssclasses` to a list containing `compact` without the dot. The `--p-spacing` rule changes paragraph spacing in Reading view.
