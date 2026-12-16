---
name: sketch-smart-animate
title: "Smart Animate and layer visibility"
description: "Match layers across frames, diagnose dissolves and trigger local visibility changes."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Smart Animate", "Dissolve", "Slide", "Visibility", "Hover"]
sources:
  - title: "Adding animations"
    url: "https://www.sketch.com/docs/prototyping/animating/"
  - title: "Customizing layer visibility"
    url: "https://www.sketch.com/docs/prototyping/customizing-layer-visibility/"
  - title: "Previewing prototypes"
    url: "https://www.sketch.com/docs/prototyping/previewing-prototypes/"
---

# Smart Animate and layer visibility

Select an interaction between frames. Open **Inspector → Prototype → Navigate → Animation** to choose a transition.

- **Instant** jumps directly. **Dissolve** crossfades. **Slide** moves a frame in from the side set in **Direction**. Adjust duration and easing on timed transitions.

- For **Smart Animate**, place layers inside both frames and match names and types exactly. Change position, size or rotation in the destination.

![Matching layer names animate geometry while mismatched layers lack a pair](./assets/smart-animate.svg)

- Color, blend and filter changes dissolve alongside geometry changes. Shapes with different point counts, borders, text, gradients and overlays have animation limits.

- For an in-place state, select a layer and open **Prototype → Visibility → +**. Set **Action** to **Show**, **Hide** or **Toggle**.

- Choose **Hover** for pointer entry or **Press** for pointer or touch input. In **⌘P** preview, press repeatedly to alternate between visible and hidden.
