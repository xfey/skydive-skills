---
name: inkscape-group-editing
title: "Group editing and extraction"
description: "Edit several siblings in isolation or extract a member without dissolving the group."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Group", "Ungroup", "Enter Group", "Pop Selected Objects out of Group"]
sources:
  - title: "Inkscape · Guide · Grouping Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/grouping.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Group editing and extraction

Edit several siblings in isolation or extract a member without dissolving the group.

1. Select siblings and group with **⌘G** (**Ctrl+G**). The group gains a common transform and can carry opacity, a mask or a clip.

2. Double-click a group with **S** to enter it. New objects join that group. Double-click empty canvas to leave one level.

![Group editing and extraction · Group · Edit inside · Extract child](./assets/controls.svg)

3. Select a child and use **Object → Pop Selected Objects out of Group** to promote it one level. The other members remain grouped.

4. Use **⇧⌘G** (**Ctrl+Shift+G**) to ungroup one level. Group-wide compositing can change when overlapping members become independent.
