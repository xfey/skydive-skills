---
name: logic-pro-bounce-in-place
title: "Bounce in Place sources, files and tails"
description: "Render regions at their original positions and control source muting, automation and visible tail length."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Bounce in Place", "Regions", "Effects Tail"]
sources:
  - title: "Apple · Logic Pro · Bounce regions in place"
    url: "https://support.apple.com/guide/logicpro/bounce-regions-in-place-lgcp8ae5826e/mac"
  - title: "Apple · Logic Pro · Bounce a track in place"
    url: "https://support.apple.com/guide/logicpro/bounce-a-track-in-place-lgcp8aa3b784/mac"
---

# Bounce in Place sources, files and tails

Bounce in Place creates editable audio at the source position. The audio file can extend beyond the visible region.

1. Select regions and press **⌃B** (`File > Bounce > Regions in Place`). For whole tracks use **⌃⌘B** (`Track in Place`).

2. For regions choose `New Track` and `Source > Mute` to keep the original editable without doubling. Leave keeps it audible. Delete removes the source regions.

3. For multiple selections use `Destination File` where available to combine, split per track or split per region. Include instrument multi-outputs for the instrument’s extra returns.

![File length and visible region](./assets/diagram.svg)

4. `Bypass Effect Plug-ins` omits inserts. `Include Volume/Pan Automation` prints those moves. Leave Normalize off to preserve relative levels.

5. `Add Effects Tail to File` renders the decay. `Add Effects Tail to Region` exposes it on the timeline. With only the first enabled, extend the region to reveal the tail later.
