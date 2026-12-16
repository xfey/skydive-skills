---
name: obsidian-bases-embeds
title: "Base files, named views and embedded definitions"
description: "Create a reusable .base file or keep a YAML view definition inside a Markdown note."
app: obsidian
app_name: "Obsidian"
app_version: "1.9+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Bases", ".base", "Insert new base", "Add view"]
sources:
  - title: "Obsidian Help · Create a base"
    url: "https://help.obsidian.md/bases/create-base"
  - title: "Obsidian Help · Bases syntax"
    url: "https://help.obsidian.md/bases/syntax"
  - title: "Obsidian Help · Views"
    url: "https://help.obsidian.md/bases/views"
---

# Base files, named views and embedded definitions

**Bases** stores view definitions. Rows represent vault files and editable note properties stay in the Markdown files.

1. In 1.9+ enable `Settings > Core plugins > Bases`. Press `⌘P` (`Ctrl+P`) for **Create new base** beside the active file or **Insert new base** to create and embed one.

2. Open the view name menu and select **Add view**. Drag views to reorder them. `![[File.base]]` uses the first view, while `![[File.base#View]]` selects one by name.

![Where a base definition lives](./assets/bases-embeds.svg)

3. For an inline definition insert a fenced `base` block. Inside it use this minimal YAML, keeping the indentation.

```base
views:
  - type: table
    name: A
```

4. In a filter, `this.file` refers to the host note when embedded, the base itself when opened directly and the active file when shown in a sidebar.
