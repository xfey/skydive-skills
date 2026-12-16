---
name: pixelmator-pro-enhance-match
title: "Auto Enhance and Match Colors"
description: "Generate editable corrections from the current image or a separate reference palette."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Auto Enhance", "ML Enhance", "ML Match Colors"]
sources:
  - title: "Automatically enhance image color in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pix72e5d7b09/mac"
  - title: "Automatically match image colors in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-ca/guide/pixelmator-pro/pixe0f950ccd/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Auto Enhance and Match Colors

1. Select the destination layer and press `A`. Click **Auto Enhance** (⇧⌘M, also called ML Enhance) to analyze its own color and tone.

2. For a reference-driven correction choose `Format > Color Adjustments > Match Colors`. Choose the source image on disk and click **Match Colors**.

3. Match Colors transfers a palette. A reference dominated by one hue can bias unrelated regions even when the subjects differ in shape.

![Target / Reference / Palette match](./assets/diagram.svg)

4. Both commands set **White Balance**, **Basic**, **Hue & Saturation**, **Selective Color** and **Color Balance**. Reopen these sections to fine-tune the result.

5. Correct an overall cast with Temperature and Tint first. If only one hue has shifted too far, reduce its shift in Selective Color to preserve other ranges.

6. Use `⌃C` for a split comparison. To compare the two commands from the same starting point, undo with `⌘Z` before running the other command.
