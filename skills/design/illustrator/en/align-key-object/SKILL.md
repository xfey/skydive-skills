---
name: illustrator-align-key-object
title: "Align panel: key objects and exact spacing between objects"
description: "The Align panel fixes a reference object and distributes neighbors by edge gaps or center distances."
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Align, key object, Distribute Spacing, artboard]
sources:
  - title: "Align or distribute selected objects"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/arrange-objects/align-and-distribute-objects.html"
  - title: "Distribute objects by specific distances"
    url: "https://helpx.adobe.com/illustrator/desktop/manage-objects/arrange-objects/distribute-objects-by-specific-distances.html"
---

# Align panel: key objects and exact spacing between objects

Choose the reference before choosing an alignment. With different object widths, equal center distances can produce uneven gaps.

1. **Choose a reference.** With **Selection (V)**, **Shift**-click to select objects. Open `Window > Align` (**Shift+F7**). **Align to Selection** uses the combined bounds. **Align to Artboard** uses the active artboard.
2. **Fix one object.** Release **Shift** and click an already selected object again. A heavy outline marks the key object and **Align to Key Object** becomes active. Click **Vertical Align Center** to match its horizontal centerline while keeping it stationary.

![Align to Key Object · Click again without Shift · Vertical Align Center](./assets/setup.svg)

3. **Choose what stays equal.** **Horizontal Distribute Center** equalizes center distances. For adjacent widths A and B at pitch p, the visible gap is **p − (A + B) ÷ 2**. Use **Distribute Spacing** to equalize gaps instead.
4. **Set a gap.** With the key object active, choose **Show Options** from the panel menu. Enter a value under **Distribute Spacing** and click **Horizontal Distribute Space** or **Vertical Distribute Space**. Zero brings adjacent bounds into contact.
5. **Calculate the span.** For N objects in a row, total width is the sum of widths plus **(N − 1) × gap**. Distribution moves objects once. After resizing a component, repeat the command to restore the spacing.

![Equal centers or equal gaps · Equal pitch, different gaps · Horizontal Distribute Space](./assets/result.svg)
