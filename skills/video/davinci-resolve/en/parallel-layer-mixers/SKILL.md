---
name: davinci-resolve-parallel-layer-mixers
title: "Parallel Mixer and Layer Mixer input priority"
description: "Branch from a common RGB input and choose equal blending or ordered compositing for overlapping corrections."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Parallel Node", "Layer Node", "Key Output", "Composite Mode"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 3333–3339"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=3333"
---

# Parallel Mixer and Layer Mixer input priority

Serial nodes pass corrected RGB downstream. Branches can qualify the same unaltered input even when one branch shifts hue.

1. On Color (**Shift+6**), select a corrector. Press **Option+P** (Windows **Alt+P**) or right-click → `Add Node > Add Parallel`. Resolve adds a sibling and a Parallel Mixer.

2. Feed both green inputs from the same source. Qualify each branch separately. The mixer combines corrections equally regardless of socket order.

3. For priority use **Option+L** (Windows **Alt+L**) on a corrector for `Add Layer`. With Normal compositing, the lowest **mixer input** is foreground where keys overlap.

![Equal parallel inputs and foreground priority at the lower layer input](./assets/diagram.svg)

4. Swap the wires at the mixer to reverse priority. Moving node boxes alone preserves socket order. A full-frame foreground can hide every higher input.

5. On the foreground corrector reduce `Key > Key Output > Gain` from **1.00** toward **0**. Right-click the Layer Mixer → `Composite Mode` to change the blend math.
