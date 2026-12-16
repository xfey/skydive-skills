---
name: sketchup-layout-dimensions
title: "LayOut dimension snaps and model labels"
description: "Distinguish model dimensions from paper distances and reconnect annotations after edits."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["LayOut", "Linear Dimension", "Auto Scale", "Reconnect to Model"]
sources:
  - title: "LayOut · Marking Dimensions"
    url: "https://help.sketchup.com/en/layout/marking-dimensions"
  - title: "LayOut · Labeling Items in Your Document"
    url: "https://help.sketchup.com/en/layout/labeling-items-your-document"
  - title: "LayOut · Perspective and Scale"
    url: "https://help.sketchup.com/en/layout/perspective-and-scale"
  - title: "SketchUp · Quick Reference Cards"
    url: "https://help.sketchup.com/en/quick-reference-cards"
---

# LayOut dimension snaps and model labels

Enable **Arrange → Object Snap**. Choose **Tools → Dimensions → Linear** (`D`). Snap both endpoints to actual geometry in the same scaled viewport, then move outward and click to place the dimension line.

- At 1:50 a 100 mm paper span can represent 5 m. Two model snaps report the model dimension. Snapping to the viewport frame or mixing model and page points can return paper distance.

- In **Dimension Style** leave **Auto Scale** on for model geometry. Turn it off only to apply a known manual scale. Set units and precision separately from the viewport scale.

![Model space  ·  5 m · Paper space  ·  100 mm](./assets/controls.svg)

- Use **Tools → Dimensions → Angular** to mark two directions. Position the dimension arc in the intended sector. Drag text away from crowded extension lines without moving the model snaps.

- After model changes, inspect red dimension alerts. Right-click → **Reconnect to Model** where the reference still exists. If a vertex was deleted, move its extension-line endpoint to a surviving inference.

- For descriptive information attach a **Label** leader to the model. Use the blue Auto-Text dropdown for scene name, component attributes or solid volume. The leader target determines which fields appear.
