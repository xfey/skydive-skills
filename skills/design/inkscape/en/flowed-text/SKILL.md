---
name: inkscape-flowed-text
title: "Text frames and subtraction shapes"
description: "Reflow paragraphs within editable boundaries or preserve their current line breaks."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Flowed text", "Flow into Frame", "Set Subtraction Frames", "Unflow"]
sources:
  - title: "Inkscape · Guide · Flowing Text into a Frame"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/flowing-text-into-frame.html"
  - title: "Inkscape · 1.4.2 source · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Text frames and subtraction shapes

Reflow paragraphs within editable boundaries or preserve their current line breaks.

1. With **Text (T)**, click for unbounded text with manual line breaks or drag a frame for automatic wrapping. Resizing a frame changes where lines break.

2. Select existing text and a shape, then use **Text → Flow into Frame** (**⌥W**, **Alt+W**). Edit the shape with **N** to reflow the text.

![Text frames and subtraction shapes · Manual breaks · Flow into Frame · Subtraction frame](./assets/controls.svg)

3. Select flowed text and an exclusion shape and choose **Text → Set Subtraction Frames**. Check for overflow after reducing the usable area.

4. **Unflow** (**⇧⌥W**, **Shift+Alt+W**) removes the frame constraint. **Convert to Text** preserves visible line placement as regular text. Resolve any overflow first.
