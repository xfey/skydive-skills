---
name: inkscape-object-properties
title: "Object IDs, labels and descriptions"
description: "Name an object for SVG references, layer navigation and descriptive metadata."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Object Properties", "ID", "Label", "Title", "Description"]
sources:
  - title: "Inkscape · Guide · The User Interface"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/interface.html"
  - title: "Inkscape · 1.4.2 source · object-properties.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/object-properties.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Object IDs, labels and descriptions

Name an object for SVG references, layer navigation and descriptive metadata.

1. Select a single object and open **Object → Object Properties** (**⇧⌘O**, **Ctrl+Shift+O**). The ID and label serve different purposes.

2. Enter a unique **ID** for references. A short identifier starting with a letter and containing no spaces is easy to use in CSS. Existing IDs cannot be reused.

![Object IDs, labels and descriptions · SVG identifier · Object label · Description](./assets/controls.svg)

3. Use **Label** for the visible name in Layers and Objects. Labels can contain spaces and may also contribute to batch export filenames.

4. Enter **Title** and **Description** to store descriptive SVG metadata. Click **Set** to commit the entries. These fields do not create visible text objects.
