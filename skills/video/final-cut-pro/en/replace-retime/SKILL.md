---
name: final-cut-pro-replace-retime
title: "Replace edits and Retime to Fit"
description: "Exchange a whole clip while preserving either source timing or target duration."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Replace", "Replace from Start", "Retime to Fit"]
sources:
  - title: "Apple · Replace clips"
    url: "https://support.apple.com/guide/final-cut-pro/replace-clips-ver4e2fcf0/mac"
  - title: "Apple · Change clip speed"
    url: "https://support.apple.com/guide/final-cut-pro/change-clip-speed-ver40b00150/mac"
---

# Replace edits and Retime to Fit

Drag a browser selection onto the body of a timeline clip. Release when a white outline surrounds the target.

1. Choose `Replace` (**⇧R**) to use the entire selection at source speed. A longer or shorter selection ripples the following clips.

2. `Replace from Start` (**⌥R**) takes the target duration starting at the source In. Allow enough media beyond that frame.

![Six seconds into four · From Start / From End / Retime to Fit](./assets/diagram.svg)

3. `Replace from End` counts backward from the source Out. Use it when the final source frame must land at the existing cut.

4. `Replace with Retime to Fit` maps both source boundaries onto the target. Speed equals source duration divided by target duration times 100%.

5. For six seconds in a four-second slot the result is **150%**. Press **⌘R** to inspect the resulting rate.
