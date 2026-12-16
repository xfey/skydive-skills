---
name: libreoffice-draw-combine-split
title: "Groups, Combine and Split"
description: "Choose between editable groups and compound shapes with holes."
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: en
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "Group", "Combine", "Split"]
sources:
  - title: "Combining Objects and Constructing Shapes"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/combine_etc.html"
  - title: "Grouping Objects"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/guide/groups.html"
  - title: "Split"
    url: "https://help.libreoffice.org/latest/en-US/text/simpress/01/13150000.html"
  - title: "Shortcut Keys for Drawings"
    url: "https://help.libreoffice.org/latest/en-US/text/sdraw/04/01020000.html"
---

# Groups, Combine and Split

Select two or more 2D objects. Draw’s **Group** and **Combine** commands retain different information.

1. Use `Shape > Group Shapes > Group` with `⌘⇧G` (`Ctrl+Shift+G`) to move or scale objects together while preserving each object’s fill, line and identity.

2. Enter the group with `F3` and exit with `⌘F3` (`Ctrl+F3`). Ungroup restores separate objects.

![Group · Combine · Split](./assets/draw-combine-split.svg)

3. Press `⌘⇧K` (`Ctrl+Shift+K`) for `Shape > Combine`. This produces one compound shape using the bottom object’s properties. Overlap between two filled outlines forms a hole.

4. `Shape > Split` separates the component paths. The original per-object styling is lost, so splitting differs from ungrouping.
