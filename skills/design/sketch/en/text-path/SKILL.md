---
name: sketch-text-path
title: "Text on Path and glyph outlines"
description: "Snap live type to a shape, release it or edit individual letters as vectors."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Text on Path", "Convert to Outlines", "glyphs"]
sources:
  - title: "Text"
    url: "https://www.sketch.com/docs/designing/text/"
  - title: "Vector editing"
    url: "https://www.sketch.com/docs/designing/vector-editing/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Text on Path and glyph outlines

In the **Layer List**, place the text immediately above its guide shape. Select the text layer and choose **Text → Text on Path**.

- Drag the text towards the shape until it snaps onto the contour. Use the text layer for editing the wording and the underlying shape for the curve.

- Double-click the text to edit. Adjust character spacing with **⌃⌥L** or **⌃⌥T** when the run needs more or less room along the curve.

![Editable text follows an arc before individual glyphs become paths](./assets/text-path.svg)

- Select the text and choose **Text → Text on Path** again to release it. The text remains editable.

- For vector editing, duplicate live type with **⌘D** first. Select the copy and choose **Layer → Convert to Outlines** (⌥⌘O).

- Expand the resulting group, select a glyph shape and press **Return** to edit points. Each character is now geometry and no longer responds to font changes.
