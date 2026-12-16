---
name: sketch-frames-artboards
title: "Frames, legacy Artboards and clipping"
description: "Choose drawn or wrapped frames, control overflow and resize a viewport independently of its children."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Frames", "Artboards", "Clip contents", "Size to Fit"]
sources:
  - title: "Frames"
    url: "https://www.sketch.com/docs/designing/frames/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
  - title: "Athens (2025.1)"
    url: "https://www.sketch.com/changelog/athens/"
---

# Frames, legacy Artboards and clipping

Use **Insert → Frame** (F) for the screen called an Artboard in classic Sketch. Since Athens (2025.1), a top-level frame can contain nested frames and stacks.

- Drag to draw a frame or choose a template in the Inspector. A drawn top-level frame starts with a white fill and **Clip contents** enabled.

- For existing layers use **Arrange → Group as Frame** (⌘F). Wrapping adds no fill. Turn on **Clip contents** to hide anything extending beyond the bounds.

![A nested frame clips overflow while the outer frame retains its size](./assets/frames-artboards.svg)

- Nested frames establish local coordinates. Select a child to read X and Y from its nearest frame. A newly drawn nested frame’s blue fill toggles with **⇧F**.

- Double-click an edge to fit one axis, a corner for both, or use **Layer → Size to Fit** (⇧⌘F). Normal resizing follows child pins and sizing.

- Hold **⌘** while resizing to leave children unchanged. In **Layer → Edit** (⌘Return), arrow keys move the frame around stationary content.
