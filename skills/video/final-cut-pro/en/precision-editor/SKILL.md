---
name: final-cut-pro-precision-editor
title: "Precision Editor and unused media handles"
description: "Expose both sides of an edit and trim against the unused source frames."
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: en
os: [macos]
tags: ["Precision Editor", "handles", "roll"]
sources:
  - title: "Apple · Use the precision editor"
    url: "https://support.apple.com/guide/final-cut-pro/use-the-precision-editor-verc1fac344/mac"
  - title: "Apple · Adjust transitions in the timeline"
    url: "https://support.apple.com/guide/final-cut-pro/adjust-transitions-in-the-timeline-vercf3c662c/mac"
---

# Precision Editor and unused media handles

The upper strip is outgoing. The lower strip is incoming. Dimmed frames extend beyond the active cut.

1. Double-click a storyline cut with **A** or **T**, or select it and press **⌃E**. Skim either dimmed strip to preview available frames.

2. Drag the vertical edit line to roll both sides together. A red edge signals the source limit.

![Available frames around the cut · Outgoing / Incoming / Unused media](./assets/diagram.svg)

3. Drag only the upper end or lower start to ripple one side. The opposite source boundary stays unchanged.

4. At a transition, drag the transition body to shift its center or an edge to adjust its length within the handles.

5. Use **,** and **.** to nudge a selected edit. Press **Esc** to close the Precision Editor.
