---
name: gimp-blend-spaces
title: "Default and Legacy blend modes"
description: "Choose a blending formula, its calculation space and how overlapping alpha is combined."
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: en
os: [macos, windows, linux]
tags: ["Layers", "Default", "Legacy", "Blend Space", "Composite Mode"]
sources:
  - title: "GIMP 3.0 — Layer Modes"
    url: "https://docs.gimp.org/3.0/en/gimp-concepts-layer-modes.html"
  - title: "GIMP 3.0 — Legacy Layer Modes"
    url: "https://docs.gimp.org/3.0/en/gimp-concepts-layer-modes-legacy.html"
  - title: "GIMP 3.0 — Image Structure Related Dialogs"
    url: "https://docs.gimp.org/3.0/en/gimp-dialogs-structure.html"
---

# Default and Legacy blend modes

Layer mode determines how colors interact. Opacity controls the strength of the resulting layer.

`Windows > Dockable Dialogs > Layers` · **Cmd+L** (Windows/Linux **Ctrl+L**)

1. Select the upper layer. The mode-group switch beside **Mode** chooses **Default** or **Legacy**. Both 2.10 and 3.0 offer these groups.
2. In Default, Multiply darkens and leaves white neutral. Screen lightens and leaves black neutral. Soft light changes contrast around mid-gray.
3. Use Legacy when matching older XCF calculations. A mode with a similar name can yield a different midtone or edge.

![Overlap · Multiply · Screen](./assets/diagram.svg)

4. Right-click the layer to inspect **Blend Space** and **Composite Space**. Start with Auto. Compare linear and perceptual RGB on partially opaque areas.
5. In **Composite Mode**, Union keeps both extents. Clip to Backdrop confines the result to underlying coverage. Intersection retains overlap only.
