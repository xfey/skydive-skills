---
name: inkscape-document-templates
title: "Document templates and defaults"
description: "Reuse page formats, grids, guides and named layers in new documents."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Save Template", "Default template", "New from Template", "Page setup"]
sources:
  - title: "Inkscape · Guide · Saving Your Work"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/saving.html"
  - title: "Inkscape · 1.4.2 source · save-template-dialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/save-template-dialog.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Document templates and defaults

Reuse page formats, grids, guides and named layers in new documents.

1. Prepare the reusable structure in a document. Use **File → Document Properties** (**⇧⌘D**, **Ctrl+Shift+D**) for units and grids. Remove any content that should not appear in every new file.

2. Choose **File → Save Template**. Enter a name and optional description, author and keywords to identify the template.

![Document templates and defaults · Page setup · Layer structure · New document](./assets/controls.svg)

3. Select **Set as default template** only for the document used by **⌘N** (**Ctrl+N**). Other templates remain available for explicit selection.

4. Use **File → New from Template** (**⌥⌘N**, **Ctrl+Alt+N**) to start from a named template. Saving edits to the new document leaves the template independent.
