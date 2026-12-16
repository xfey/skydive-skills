---
name: obsidian-bases-kanban
title: "Kanban columns and property changes in Bases"
description: "Group files into columns, move cards to update note values and distinguish read-only grouping fields."
app: obsidian
app_name: "Obsidian"
app_version: "1.14+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Bases", "Kanban", "Group by", "Column width"]
sources:
  - title: "Obsidian Help · Kanban view"
    url: "https://help.obsidian.md/bases/views/kanban"
  - title: "Obsidian Help · Views"
    url: "https://help.obsidian.md/bases/views"
---

# Kanban columns and property changes in Bases

Obsidian 1.14+ includes a Kanban layout in **Bases**. Each column represents one value of the grouping property.

1. Enable `Settings > Core plugins > Bases`. In the view menu choose **Add view** and set **Layout** to **Kanban**. Adjust **Column width** in view settings.

2. In `Group > Group by` choose an editable note property. Missing values appear in **None**. Click + in a column to create a note with its value.

![Dragging a card writes the destination value](./assets/bases-kanban.svg)

3. Drag Markdown cards between columns to change that property. When grouping by `file.folder`, dragging moves the actual file. Formula groups and other file properties prevent card moves.

4. Drag a column heading to arrange columns manually. In **Group**, change **Manual** back to an automatic sort to restore all groups.
