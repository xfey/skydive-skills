---
name: gimp-brush-spacing
title: "Brush tips, spacing and reusable stamps"
description: "Set the interval between brush impressions and save a custom tip."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Brushes", "Brush tip", "25% spacing", "Joined stroke", "Paint & Type"]
sources:
  - title: "GIMP 3.0 — Brushes Dialog"
    url: "https://docs.gimp.org/3.0/en/gimp-brush-dialog.html"
  - title: "GIMP 3.0 — Paintbrush"
    url: "https://docs.gimp.org/3.0/en/gimp-tool-paintbrush.html"
  - title: "GIMP 3.0 — Creating a brush quickly"
    url: "https://docs.gimp.org/3.0/en/gimp-creating-brush-quickly.html"
---

# Brush tips, spacing and reusable stamps

A stroke is a sequence of impressions. Spacing is relative to brush size.

`Windows > Dockable Dialogs > Brushes`

1. Create a generated brush or duplicate an editable one. Set radius, hardness, aspect ratio and angle in the brush editor.
2. Choose Paintbrush (**P**) and set the working diameter in Tool Options. This overrides size for the current tool.
3. At a 40 px diameter, **25%** spacing gives roughly 10 px between dabs. Reduce it for smoother joins or exceed 100% for separated stamps.

![Brush tip · 25% spacing · Joined stroke](./assets/diagram.svg)

4. For a sampled tip select and copy pixels. Choose the clipboard brush to test it before saving.
5. Use `Edit > Paste as > Paste as New Brush` to name the tip and assign spacing. A grayscale mask takes foreground color while a color brush keeps its own hues.
