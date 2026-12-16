---
name: pixelmator-pro-text-outlines
title: "Hollow text, vector outlines and pixel conversion"
description: "Choose the text representation that preserves typing, exposes anchors or allows pixel retouching."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Outline", "Convert to Shape", "Convert to Pixels"]
sources:
  - title: "Convert text into a shape or pixel layer in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-au/guide/pixelmator-pro/pix813373f6a/mac"
  - title: "Edit vector paths in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pix96f612bcc/mac"
  - title: "Convert text into an outline"
    url: "https://support.pixelmator.com/pixelmator-pro-user-guide/use-the-type-tool/convert-text-into-an-outline"
---

# Hollow text, vector outlines and pixel conversion

1. Select a text layer. For hollow characters choose `Format > Font > Outline`. This is a font appearance command. Use Type to edit the wording.

2. Before changing the layer type, duplicate with `⌘J` and hide the original. Resolve fonts, line breaks and tracking on the live version first.

3. Choose `Format > Convert to Shape` for scalable letterforms. The resulting layer contains vector geometry and loses text insertion and font controls.

![Hollow type / Shape anchors / Raster edges](./assets/diagram.svg)

4. Press `V`, Control-click the shape and choose **Make Editable**. Drag an anchor or direction handle. Double-click a segment to add a point where the contour needs more control.

5. For a raster result start from the text layer and choose `Format > Convert to Pixels`. Set the output size first because the edges now depend on pixel resolution.

6. Use **Erase** (`E`) or retouching brushes on the pixel layer. For a spelling change restore the live duplicate, correct it and repeat the conversion.
