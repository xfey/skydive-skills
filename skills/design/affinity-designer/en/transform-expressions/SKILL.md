---
name: affinity-designer-transform-expressions
title: "Transform expressions and scale overrides"
description: "Compute dimensions from other fields and control which properties follow resizing."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Anchor point", "Transform separately", "Scale Override", "Expressions"]
sources:
  - title: "Affinity Designer 2 · Transform panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/transformPanel.html"
  - title: "Affinity Designer 2 · Transforming objects"
    url: "https://affinity.help/designer2/en-US.lproj/pages/ObjectControl/transform.html"
  - title: "Affinity Designer 2 · Expressions for field input"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Workspace/expressions.html"
---

# Transform expressions and scale overrides

Compute dimensions from other fields and control which properties follow resizing.

1. Select an object and open **Window > Transform**. Choose a point on the anchor selector before entering **X**, **Y**, **W** or **H**. Resizing from the center keeps that point fixed.

2. Unlink dimensions for an independent calculation. Enter `w/2` in **H** for half the width. Enter `+=20` in **X** to move 20 document units right, or `*1.2` in **W** for a 20% increase.

![Transform expressions and scale overrides · Anchor point · Transform separately · Scale Override](./assets/controls.svg)

3. For a multiple selection enable **Move Tool > Transform Objects Separately**. Enter `=100px` in **W** to give every item an absolute width of 100 px. The leading equals sign matters.

4. Enable **Scale Override** and open its arrow. Set line weights, shape corners, effect radii or text frame contents individually to **Scale with object** or **Locked** before resizing.
