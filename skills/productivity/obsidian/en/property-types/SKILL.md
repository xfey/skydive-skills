---
name: obsidian-property-types
title: "Property types and YAML frontmatter"
description: "Set vault-wide types, enter dates and lists correctly and switch between fields and source."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Property type", "YAML", "Checkbox", "Date & time"]
sources:
  - title: "Obsidian Help · Properties"
    url: "https://help.obsidian.md/properties"
  - title: "Obsidian Help · Properties view"
    url: "https://help.obsidian.md/plugins/properties"
---

# Property types and YAML frontmatter

The property editor writes YAML between two `---` lines at the very start of the note. Each key appears once.

1. Press `⌘;` (`Ctrl+;`) or choose `More options > Add file property`. Enter a key and click its type icon. The type applies to that key across the vault.

2. **Text** holds a single string, **List** takes multiple entries. In YAML quote internal links such as `"[[Note]]"`. **Number** takes numeric values without units.

![Field controls and their YAML values](./assets/property-types.svg)

3. **Checkbox** stores `true` or `false`. **Date** uses `YYYY-MM-DD`. **Date & time** adds local time, as in `2026-01-02T09:30:00`. The picker follows system locale.

4. Use `Settings > Editor > Properties in document` for **Visible**, **Hidden** or **Source**. Choose source to inspect indentation or nested YAML.
