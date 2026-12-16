---
name: sketch-text-sizing
title: "Text sizing, baselines and OpenType"
description: "Map auto width and height to Fit or Fixed axes and control line metrics and font features."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Auto Width", "Auto Height", "Fixed Size", "OpenType", "baseline"]
sources:
  - title: "Text"
    url: "https://www.sketch.com/docs/designing/text/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Text sizing, baselines and OpenType

Use **Insert → Text** (T). Click for expanding text or drag out a box. Set **Width** and **Height** independently in the Inspector.

- For **Auto Width** choose Fit width and Fit height. The layer grows with each line. For **Auto Height** use Fixed width and Fit height so wrapping adds height.

- For **Fixed Size** fix both axes. The box retains its dimensions as text changes. Use **Relative** for an axis that should follow its parent.

![The same text expands, wraps or stays in a fixed box](./assets/text-sizing.svg)

- Set character spacing, line height and paragraph spacing separately. Clear **Line** and press **Return** to restore automatic line height. Manual changes preserve the first baseline.

- Select text and choose **Text → OpenType Features**. Enable supported alternates, ligatures or number forms. The available controls depend on the font.

- For a variable font use its Inspector axes. **⌃⌥L** loosens character spacing and **⌃⌥T** tightens it independently of font weight.
