---
name: final-cut-pro-color-adjustments
title: "Color Adjustments and animated exposure"
description: "Set an editable automatic correction and interpolate a lighting change."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Color Adjustments", "Enhance Light and Color", "keyframes"]
sources:
  - title: "Apple · Use the Color Adjustments effect"
    url: "https://support.apple.com/guide/final-cut-pro/use-the-color-adjustments-effect-ver21fdaa1d9/mac"
  - title: "Apple · Keyframe color corrections"
    url: "https://support.apple.com/guide/final-cut-pro/keyframe-color-corrections-vere6ff000b0/mac"
  - title: "Apple · Add color correction effects"
    url: "https://support.apple.com/guide/final-cut-pro/add-color-correction-effects-ver9f5631358/mac"
---

# Color Adjustments and animated exposure

Each correction has its own keyframe control. Put a changing exposure in a separate correction to keep the base grade constant.

1. Park on a representative frame and use `Modify > Enhance Light and Color` (**⌃⌥⌘O**). Inspect the resulting Color Adjustments values with **⌘6**.

2. Check `Control Range` against the clip’s dynamic range. The Light and Color enhancement buttons allow independent recalculation.

![Constant grade, changing compensation · Base grade / Exposure / Time](./assets/diagram.svg)

3. Add another Color Adjustments correction with **⌥⌘O**. Position the playhead before the light change and click the correction’s diamond.

4. Move past the change. Adjust Exposure for a stronger highlight response or Brightness for an overall shift. Confirm a second yellow keyframe.

5. Press **⌃V** and drag the correction’s keyframes horizontally. Closer spacing makes the compensation faster.
