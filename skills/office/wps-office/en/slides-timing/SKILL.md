---
name: wps-office-slides-timing
title: "Animation start modes, delay and triggers"
description: "Schedule overlapping effects or start a sequence from a particular object."
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: en
os: [macos, windows]
tags: ["WPS Presentation", "Triggers", "Timing", "With Previous", "After Previous"]
sources:
  - title: "Guide to Using Animation Timing Feature in WPS Slides for Mac"
    url: "https://help.wps.com/c/wps-slides-animation-design/2112736169515741186-guide-to-using-animation-timing-feature-in-wps-slides-for-mac"
  - title: "WPS Slides Animation Timing Feature User Guide"
    url: "https://help.wps.com/c/wps-slides-animation-design/2104502242584940546-wps-slides-animation-timing-feature-user-guide"
  - title: "Guide to Using Animation Effects Feature in WPS Slides for Mac"
    url: "https://help.wps.com/c/wps-slides-animation-design/2112737086747111425-guide-to-using-animation-effects-feature-in-wps-slides-for-mac"
---

# Animation start modes, delay and triggers

Select an effect in Presentation and open `Animation > Timing`. **Duration** is its playback time. **Delay** offsets the start event.

1. **On Click** waits for a new click. **With Previous** starts from the preceding effect’s start. **After Previous** counts from its end.

2. If A lasts 2 seconds and B has a 0.5 second delay, B starts at 0.5 seconds with A or 2.5 seconds after A’s start in sequential mode.

![A · With Previous · After Previous](./assets/slides-timing.svg)

3. Expand the animation options and open **Timing > Triggers**. Choose the click target explicitly when another object should start this effect.

4. Set **Repeat** for multiple cycles. Test object clicks in slide show mode, since a pane preview can play effects without testing hit areas.
