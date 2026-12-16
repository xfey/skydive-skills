---
name: sketch-stack-sizing
title: "Stack sizing, wrap and minimums"
description: "Allocate spare space with Fit, Fill, Fixed and Relative sizing and control when rows wrap."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Hug", "Fit", "Fill", "Fixed", "Wrap", "min size"]
sources:
  - title: "Stack Layout"
    url: "https://www.sketch.com/docs/designing/stack-layout/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Stack sizing, wrap and minimums

Select a stack (⌘L to create one). Set each axis separately in **Inspector → Layout**. Sketch calls content hugging **Fit**.

- **Fit** follows contents plus padding. Dragging a stack edge switches it to **Fixed**. Double-click that edge to restore Fit. Among ordinary items, only text supports Fit.

- For nested stacks or items, **⌥**-double-click an edge for **Fill**. With inner width 240, one fixed 60 and two gaps of 10, two Fill items each get 80.

![A fixed item and two equal Fill items share an inner width of 240](./assets/stack-sizing.svg)

- **Relative** allocates a percentage. With zero gaps and padding, a 50-point fixed item in a 100-point row leaves 25 for each of two 50% items.

- Enable **Constrain Size** on a flexible axis for absolute minimums and maximums. Switching to Fixed hides stored limits. Turning the control off clears them.

- For **Stack → Wrap**, fix the width of a horizontal stack or height of a vertical one. **Ignore stack layout** (⇧⌘I) takes a selected item out of the flow.
