---
name: illustrator-intertwine-rings
title: "Weave two rings into an editable monogram"
description: "Reverse one crossing locally, then refine the weave without cutting the ring paths."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Intertwine, logo, overlap, stacking order]
sources:
  - title: "Intertwine objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/create-intertwined-objects.html"
---

# Weave two rings into an editable monogram

For a chain link, the same ring must pass over at one crossing and under at the other.

1. Overlap two unfilled circles with contrasting **16 pt** strokes. Keep the two crossing regions separate. Select both rings with **Selection (V)**.
2. Choose `Object > Intertwine > Make`. Hover over the upper crossing and click when only that region highlights.

![Isolate one crossing · Orange above at both joins · Loop around the upper join](./assets/setup.svg)

3. If a nearby stroke catches the pointer, draw a closed loop around just the upper crossing instead. **Shift**-drag draws a rectangular region.
4. Select the group and choose `Object > Intertwine > Edit` to change another crossing. With three strands, encircle the junction, then right-click the highlighted strand to set its order.
5. Drag another path into the existing **Intertwine** group in `Window > Layers`. Nested intertwines are unsupported. Use `Object > Intertwine > Release` to restore global stacking.

![Read each strand through the join · Upper crossing · teal above · Lower crossing · orange above](./assets/result.svg)
