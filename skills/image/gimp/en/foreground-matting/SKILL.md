---
name: gimp-foreground-matting
title: "Foreground extraction and matting refinement"
description: "Classify uncertain edge pixels with foreground and background strokes."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Foreground Select", "Matting Levin", "Matting Global", "Preview mask", "Selections"]
sources:
  - title: "GIMP 3.0 — Foreground Select"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-foreground-select.html"
  - title: "GIMP 3.0 — Using Quick Mask Mode"
    url: "https://docs.gimp.org/3.0/en/gimp-using-quickmask.html"
---

# Foreground extraction and matting refinement

The outer contour defines a search area. The strokes inside it supply color samples for the matte.

`Tools > Selection Tools > Foreground Select`

1. Enclose the foreground loosely, leaving a narrow background margin. Press **Enter** to enter marking mode.
2. Draw through representative foreground colors and textures. Keep the brush inside definite foreground.
3. Use **Draw background** where the estimate includes unwanted patches. Mark ambiguous transitions as unknown to recalculate them.

![Search area · Color strokes · Matte](./assets/diagram.svg)

4. Toggle **Preview mask** and refine with a smaller brush. Try Matting Global if Matting Levin consumes too much memory.
5. Click **Select** to accept. Pass the result to a layer mask initialized from the selection to retain partially selected edges.
