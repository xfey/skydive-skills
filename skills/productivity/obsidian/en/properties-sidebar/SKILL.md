---
name: obsidian-properties-sidebar
title: "File properties and vault-wide property management"
description: "Edit values beside a note, find every use of a key and rename it across the vault."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Properties view", "Show all properties", "Show file properties"]
sources:
  - title: "Obsidian Help · Properties view"
    url: "https://help.obsidian.md/plugins/properties"
  - title: "Obsidian Help · Properties"
    url: "https://help.obsidian.md/properties"
  - title: "Obsidian Help · Aliases"
    url: "https://help.obsidian.md/aliases"
---

# File properties and vault-wide property management

**Properties view** adds two sidebar views. One follows the active file. The other lists keys across the vault.

1. Enable `Settings > Core plugins > Properties view`. Press `⌘P` (`Ctrl+P`) and run **Show file properties**. Edit **File properties** here even when in-document fields are hidden.

2. Run **Show all properties** to open **All properties**. Sort by name or **Frequency (high to low)**. Click a key to populate Search with its property expression.

![From a local value to every file using its key](./assets/properties-sidebar.svg)

3. Right-click the key in **All properties** to rename it globally. Editing one value in **File properties** changes only the active file.

4. Keep the reserved list keys literal. `aliases` supplies alternate names, `tags` stores tags without `#`, and `cssclasses` assigns CSS class names without dots.
