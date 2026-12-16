---
name: affinity-designer-fill-rules
title: "Alternate and winding fill rules"
description: "Diagnose solid centers and holes in overlapping subpaths before SVG export."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Alternate", "Winding +2", "Winding 0", "Fill Mode", "Reverse Curve"]
sources:
  - title: "Affinity Designer 2 · Fill modes"
    url: "https://affinity.help/designer2/en-US.lproj/pages/CurvesShapes/fillMode.html"
  - title: "Affinity Designer 2 · Edit curves and shapes"
    url: "https://affinity.help/designer2/en-US.lproj/pages/CurvesShapes/edit_linesAndShapes.html"
  - title: "Affinity Designer 2 · Node Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_node.html"
---

# Alternate and winding fill rules

Diagnose solid centers and holes in overlapping subpaths before SVG export.

1. Select a self-intersecting curve or a multi-curve object and choose **Layer > Fill Mode**. Apply the rule to one object containing the paths. Separate filled layers composite independently.

2. **Alternate** counts boundary crossings from a point to the outside. An odd count fills, an even count clears. Two nested loops leave a hole regardless of direction.

![Alternate and winding fill rules · Alternate · Winding +2 · Winding 0](./assets/controls.svg)

3. **Winding** counts opposite crossings with opposite signs. Two loops in the same direction total ±2 and fill the center. Reverse one loop to total zero and open the hole.

4. Use **Node Tool (A) > View > Show Orientation** to read direction from the red segment. Select a node on the inner loop and apply **Reverse Curve** to change the winding contribution.
