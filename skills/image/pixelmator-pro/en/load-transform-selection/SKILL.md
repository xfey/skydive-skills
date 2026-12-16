---
name: pixelmator-pro-load-transform-selection
title: "Load, invert and convert selections to shapes"
description: "Reuse layer transparency or grayscale as a selection and reshape the outline independently."
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: en
os: [macos]
tags: ["Load Selection", "Invert Selection", "Convert to Shape"]
sources:
  - title: "Make intelligent selections in Pixelmator Pro on Mac"
    url: "https://support.apple.com/en-gb/guide/pixelmator-pro/pixefcaa405e/mac"
  - title: "Modify selections in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix6e781ba66/mac"
  - title: "Keyboard shortcuts and gestures in Pixelmator Pro on Mac"
    url: "https://support.apple.com/guide/pixelmator-pro/pix71a3304c4/mac"
---

# Load, invert and convert selections to shapes

1. ⌘-click a layer thumbnail or use `Edit > Load Selection` (⌥⌘L) to load its opaque footprint. A fully opaque photo yields the entire rectangle.

2. Use `⇧⌥⌘L` to load a grayscale selection when brightness should control coverage. Light pixels contribute more than dark pixels.

3. `Edit > Invert Selection` (⇧⌘I) exchanges inside and outside. `⌘I` instead inverts image colors.

![Layer alpha / Inverse area / Vector outline](./assets/diagram.svg)

4. In a selection tool’s **New** mode use arrows for 1 px or ⇧-arrows for 10 px. Control-click inside and choose **Transform Selection** to reshape the boundary.

5. ⇧-drag a selection handle to constrain proportions. Restore missing handles via `View > Overlays > Layer and Selection Handles`.

6. Choose `Format > Convert to Shape` for a vector contour. Use a mask for continuous transparency instead. `⌘D` clears an active selection.
