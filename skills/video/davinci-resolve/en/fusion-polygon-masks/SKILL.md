---
name: davinci-resolve-fusion-polygon-masks
title: "Fusion Polygon masks and Paint Mode operations"
description: "Chain masks, subtract holes and intersect soft selections before applying an effect."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Polygon", "Effect Mask", "Paint Mode", "Subtract", "Multiply"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1673–1685"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1673"
---

# Fusion Polygon masks and Paint Mode operations

An **Effect Mask** blends processed pixels with the node’s original input. White applies the effect, black bypasses it and gray mixes the two.

1. In Fusion (**Shift+5**), insert `Blur` between MediaIn1 and MediaOut1. In empty space press **Shift+Space** → `Polygon`. Connect its output to Blur’s blue input and view Blur with **2**.

2. Select Polygon. Click for corners, drag while placing a point for Bézier handles and click the first point to close. Use `Soft Edge` for feathering and `Invert` for the complement.

3. Connect mask **A** into the blue input of mask **B**, then **B** into Blur. The downstream mask now exposes `Paint Mode`. Draw B across part of A.

![Coverage, cutout and intersection of two overlapping masks](./assets/diagram.svg)

4. `Merge` combines coverage. `Subtract` cuts B from A. `Multiply` retains overlap and multiplies fractional coverage, so two **0.5** edges yield **0.25**.

5. Press **1** on B to inspect the combined matte. On a Merge node the same mask reveals the background outside the shape. For actual transparency use a transparent background.
