---
name: gimp-text-layout
title: "Editable text boxes, spacing and overrides"
description: "Control wrapping, paragraph spacing and local formatting without losing the text layer."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Text", "Fonts", "Kerning", "Line spacing", "Text box"]
sources:
  - title: "GIMP 3.0 — Text"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-text.html"
  - title: "GIMP 3.0 — Text"
    url: "https://docs.gimp.org/3.0/en/gimp-using-text.html"
  - title: "GIMP 3.0 — Fonts Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-font-dialog.html"
---

# Editable text boxes, spacing and overrides

A click starts a dynamic box. A drag establishes a fixed frame that wraps lines.

`Tools > Text` · **T**

1. Choose the font in Tool Options or `Windows > Dockable Dialogs > Fonts`. Set the unit explicitly when sizing for screen or print.
2. Drag the box handles to constrain width. Increase frame height if wrapped lines are hidden.
3. Adjust alignment, first-line indent, line spacing and letter spacing in Tool Options for the text layer.

![Dynamic · Fixed width · Line spacing](./assets/diagram.svg)

4. Select a character range on the canvas to change its font, size, baseline or pair spacing in the floating toolbar. Clear local formatting to inherit layer settings again.
5. Click the text with **T** to revise it. Duplicate the text layer before raster transforms that may discard editability.
