---
name: after-effects-shared-track-mattes
title: "Track Matte sources, Alpha and Luma modes"
description: "Route one source to multiple layers, invert individual results and manage soft-edge opacity."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Track Matte, Alpha Matte, Luma Matte, invert, transition]
sources:
  - title: "Track Mattes and Traveling Mattes"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-transparency-and-compositing/work-with-track-mattes-and-traveling-mattes/track-mattes-and-traveling-mattes.html"
  - title: "School of Motion • How To Use Track Mattes in After Effects"
    url: "https://schoolofmotion.com/blog/how-to-use-track-mattes-in-after-effects"
---

# Track Matte sources, Alpha and Luma modes

A track matte reads another layer’s transparency or brightness. Each receiving layer chooses its own source channel and inversion state.

1. Press **F4** in the Timeline to show **Modes**, or **Control-click** a column header (Windows **right-click**) and choose `Columns > Modes`. The matte source may sit anywhere in the same composition.

2. In the receiving layer’s **Track Matte** column, select a source or drag the matte pick whip to it. Leave the source’s video switch off to use it only as a matte.

3. Choose **Alpha Matte** for opacity or **Luma Matte** for brightness. Opaque black passes fully in Alpha mode and blocks in Luma mode. Opaque white passes in both.

![One hidden source drives standard and inverted alpha mattes](./assets/routing.svg)

4. Assign the source to another layer and toggle **Invert** there for the complementary result. Animate **Position (P)** or **Scale (S)** on the matte source to move all linked boundaries together.

![Alpha and Luma responses to opaque black, gray and white](./assets/channels.svg)

5. With **Normal** blending, two complementary 50% layers produce **75%** combined opacity. For an opaque composite with soft edges, leave the bottom layer fully visible and apply the matte only to the upper layer.
