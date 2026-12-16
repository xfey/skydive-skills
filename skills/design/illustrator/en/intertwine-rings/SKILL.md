---
name: illustrator-intertwine-rings
title: "Intertwine: local stacking order and overlap selection"
description: "Intertwine reverses stacking at selected crossings while preserving continuous paths and the order elsewhere."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Intertwine, overlap, stacking order]
sources:
  - title: "Intertwine objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/reshape-transform-objects/create-intertwined-objects.html"
---

# Intertwine: local stacking order and overlap selection

The Intertwine group stores local stacking changes. Each crossing can have a different object in front.

1. **Make a group.** Select overlapping objects with **V** and choose `Object > Intertwine > Make`. Illustrator adds an **Intertwine** group in `Window > Layers`.
2. **Pick a crossing.** Hover over a two-object overlap and click the highlight to swap the order there. Other crossings retain their order.

![Isolate one crossing · Orange above at both joins · Loop around the upper join](./assets/setup.svg)

3. **Limit the area.** Draw a closed loop around the crossing or hold **Shift** while dragging a rectangle. Keep adjacent overlaps outside the selection.
4. **Order multiple paths.** Enclose the overlap, hover over the desired path and right-click it. Move it one level forward or backward, or send it directly to the front or back.
5. **Revise.** Use `Object > Intertwine > Edit` or drag additional paths into the group in **Layers**. Nested intertwines, Live Paint, repeats and graphs are unsupported. **Release** restores the original objects.

![Read each strand through the join · Upper crossing · teal above · Lower crossing · orange above](./assets/result.svg)
