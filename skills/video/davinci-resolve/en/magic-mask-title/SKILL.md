---
name: davinci-resolve-magic-mask-title
title: "AI Magic Mask 2 tracking and Alpha Output wiring"
description: "Track a selection in Studio, refine individual frames and route the key separately from RGB for timeline compositing."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [Magic Mask 2, Alpha Output, Text+, occlusion, Studio]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · 139 · Magic Mask"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Darren Mostyn · AI Magic Mask in Resolve 20"
    url: "https://www.youtube.com/watch?v=DmQKedj3r2E"
---

# AI Magic Mask 2 tracking and Alpha Output wiring

A mask limits the correction on its node. **Alpha Output** exposes the key as clip opacity so lower tracks show through.

1. On `Edit` (**Shift+4**) place the foreground above the background. For an intervening graphic, **Option-drag** (Windows **Alt-drag**) V1 to V3 in sync and put `Effects > Titles > Text+` on V2.

![Aligned picture, title and masked foreground tracks](./assets/stack.svg)

2. On `Color` (**Shift+6**) select the foreground and open `AI Magic Mask 2`. Use **+** clicks to include detail and **−** clicks to exclude it. Enable `Toggle Mask Overlay`.
3. Click `Track Forward and Reverse`. On a missed frame use the + or − paint brush for a one-frame repair. For a longer error refine the clicks and track the affected range again.
4. Right-click empty node space → `Add Alpha Output`. Connect the mask node’s blue square to the blue output on the right. Keep the green RGB path intact. Turn off the overlay.

![Green image and blue key follow separate paths out of V3](./assets/alpha.svg)

5. White reveals the upper clip, black exposes lower tracks. If the entire frame stays opaque, check the blue connection and look for a solid white matte.
