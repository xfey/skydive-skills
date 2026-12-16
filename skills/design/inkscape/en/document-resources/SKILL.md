---
name: inkscape-document-resources
title: "Document resources and linked media"
description: "Locate dependencies and remove unused definitions before packaging SVG files."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Document Resources", "Clean Up Document", "Linked images", "Media ZIP"]
sources:
  - title: "Inkscape · Guide · Saving Your Work"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/saving.html"
  - title: "Inkscape · 1.4.2 source · document-resources.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/document-resources.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Document resources and linked media

Locate dependencies and remove unused definitions before packaging SVG files.

1. Open **File → Document Resources** to inspect fonts, images, styles and reusable definitions. Distinguish embedded data from file references.

2. Locate a linked image and use its context menu to embed it when portability matters. Embedding increases SVG size and stops external changes from updating it.

![Document resources and linked media · Definitions · Linked images · Media archive](./assets/controls.svg)

3. Use **File → Clean Up Document** on a copy to remove unreferenced definitions. Unused gradients or symbols saved for later reuse may also be removed.

4. For an archive of external media, choose **Compressed Inkscape SVG with media** under **File → Save a Copy**. Check font availability separately on the destination system.
