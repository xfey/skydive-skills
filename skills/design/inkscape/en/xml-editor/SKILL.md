---
name: inkscape-xml-editor
title: "XML Editor nodes and references"
description: "Inspect the SVG element tree and distinguish labels, IDs and referenced definitions."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["XML Editor", "Attributes", "ID", "defs"]
sources:
  - title: "Inkscape · Guide · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 source · xml-tree.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/xml-tree.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# XML Editor nodes and references

Inspect the SVG element tree and distinguish labels, IDs and referenced definitions.

1. Select an object and open **Edit → XML Editor** with **⇧⌘X** (**Ctrl+Shift+X**). Expand its parent to inspect sibling order and the selected element’s attributes.

2. An **id** must be unique. **inkscape:label** is a display name. Changing a label alone preserves references that use the ID.

![XML Editor nodes and references · Element tree · Unique ID · Shared reference](./assets/controls.svg)

3. Follow a paint value such as **url(#g1)** to the matching definition in **defs**. Editing that definition changes all users. Check references before renaming an ID.

4. Edit an attribute value and confirm it in the editor. Drag nodes to reorder them. Moving an element into a different group can change inherited styles and transforms.
