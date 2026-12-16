---
name: davinci-resolve-shot-match-shared-nodes
title: "Match reverse angles with RGB Parade and Shared Nodes"
description: "Compare a still against a reverse shot, balance each angle and link one scene-wide look."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: [shot matching, Parade, stills, Shared Nodes]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Colorist Guide"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf"
  - title: "DaVinci Resolve 20 Reference Manual · Using Shared Nodes · pp. 3297–3299"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf"
  - title: "Cullen Kelly · Shot balance"
    url: "https://www.youtube.com/watch?v=zudyhWzuwVE"
---

# Match reverse angles with RGB Parade and Shared Nodes

Use a neutral prop visible in both shots. A white shirt is more reliable than matching the highest peak when one angle includes a window.

1. On `Color`, right-click the viewer on a balanced shot → `Grab Still`. Select the reverse shot and double-click the still in `Gallery`. Drag the wipe across the prop. **Option+W** (Windows **Alt+W**) swaps sides.
2. Choose `Scopes > Parade` and RGB. In `Primaries > Color Bars`, match dark detail with `Lift`, the shirt with `Gain`, then faces with `Gamma`. Compare channel spacing within each patch.

![The reverse angle has a blue-heavy shirt before the trim](./assets/parade.svg)

3. Disable `Image Wipe`. On the reference shot add a serial node with **Option+S** (Windows **Alt+S**), label it **Scene**, set the desired contrast and right-click → `Save as Shared Node`.
4. On the reverse shot right-click empty node space → `Add Node > Scene`. Insert it in the green connection after balance. Toggle `Lock Node` off to adjust both shots, then lock again.
5. For a single pale face, correct the local node before Scene. `Convert to Corrector` breaks the link for just that instance.

![Two independent balances feed instances of the same look](./assets/link.svg)
