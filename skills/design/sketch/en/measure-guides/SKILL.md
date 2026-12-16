---
name: sketch-measure-guides
title: "Ruler guides and distance measurements"
description: "Measure layer gaps and type baselines relative to the nearest frame and clear guides by axis."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["rulers", "guides", "measure", "baseline"]
sources:
  - title: "The Canvas"
    url: "https://www.sketch.com/docs/interface-and-settings/the-mac-app-interface/the-canvas/"
  - title: "Frames"
    url: "https://www.sketch.com/docs/designing/frames/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Ruler guides and distance measurements

**View → Canvas → Show Rulers** (⌃R) reveals both rulers. Click the horizontal ruler for a vertical guide or the vertical ruler for a horizontal one.

- Select a layer. Its extent lights up on the rulers. In nested frames the origin moves to the closest frame’s top-left corner.

- Keep that selection and hold **⌥** over a second layer to read distances. Hover without clicking to keep the first layer as the reference.

![Edge gap between two layers and the baseline inside a text box](./assets/measure-guides.svg)

- For text, hold **⌃⌥** over the target to measure to the baseline or cap height. This excludes the extra space between glyphs and the text box edge.

- Move a guide by dragging its mark within the ruler. Drag vertical guides to either side of the window to remove them, horizontal guides to the top or bottom.

- Right-click a ruler for **Remove Vertical Guides** or **Remove Horizontal Guides**. Hiding the rulers with **⌃R** keeps the guides for later.
