---
name: premiere-pro-nested-picture-in-picture
title: "Nested Sequences: Shared Edits and Instance Motion"
description: "Transform layered clips as one unit while keeping internal edits shared across nested instances."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["nest", "picture in picture", "Motion", "sequence reuse"]
sources:
  - title: "Manage nested sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/edit-nested-sequences/about-nested-sequences.html"
  - title: "Nest sequences in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/edit-nested-sequences/nest-a-sequence-in-another-sequence.html"
  - title: "Animate layers using Properties panel in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-properties-panel.html"
---

# Nested Sequences: Shared Edits and Instance Motion

Nesting replaces a timeline selection with a sequence clip. The internal stack remains editable.

1. Select the clips to combine, right-click **Nest** and name the new sequence. Leave any independently mixed audio or background layers outside the selection.

2. Select the nest and press **Shift+5** for **Effect Controls > Motion**. **Scale** changes the composite size. **Position** locates its anchor point in parent-sequence pixels.

![Inner stack and separate background](./assets/nest.svg)

3. Enable a stopwatch and change the value at another frame. The outer animation transforms all internal layers together, preserving their relative positions.

4. Drag the source sequence from **Project** again with nesting enabled. Each use has independent outer effects. Double-click the nest to edit shared contents.

5. If the source grows, extend the outer Out to expose added frames. For independent internal edits, duplicate the sequence in **Project** before inserting it.

![Scaling the composite as one unit](./assets/before-after.png)
