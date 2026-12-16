---
name: affinity-designer-constraints
title: "Constraints, edge anchors and proportional fit"
description: "Control a child’s position and scaling as its parent changes proportions."
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: en
os: [macos, windows]
tags: ["Anchor", "Min Fit", "Max Fit", "Constraints", "Lock Children"]
sources:
  - title: "Affinity Designer 2 · Constraints panel"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Panels/constraintsPanel.html"
  - title: "Affinity Designer 2 · Constraints"
    url: "https://affinity.help/designer2/en-US.lproj/pages/DesignAids/constraints.html"
  - title: "Affinity Designer 2 · Move Tool"
    url: "https://affinity.help/designer2/en-US.lproj/pages/Tools/tools_move.html"
---

# Constraints, edge anchors and proportional fit

Control a child’s position and scaling as its parent changes proportions.

1. Select a nested child and open **Window > Constraints**. The outer square represents its parent. For an artboard, first select the board and clear **Lock Children** on the context toolbar.

2. Click a double arrow inside the inner square to turn off scaling on that axis. A gray dashed arrow keeps that dimension fixed. A solid white arrow allows scaling.

![Constraints, edge anchors and proportional fit · Anchor · Min Fit · Max Fit](./assets/controls.svg)

3. Click between boxes to anchor an edge at its current inset. Anchor opposite edges and the child must stretch between them, indicated by a dashed white arrow.

4. For proportional scaling without anchors, **Min Fit** keeps the entire child visible. **Max Fit** covers the parent and can clip excess content when the parent changes aspect ratio.
