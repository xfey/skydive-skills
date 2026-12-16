---
name: cinema-4d-field-memory
title: "Decay, Delay and Freeze modifier layers"
description: "Control whether sampled weights fade, lag behind a change or spread to neighbors over successive frames."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Fields", "Decay", "Delay", "Freeze"]
sources:
  - title: "Cinema 4D 2026 · Decay"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLDECAY.html"
  - title: "Cinema 4D 2026 · Delay"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLDELAY.html"
  - title: "Cinema 4D 2026 · Freeze"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLPROXIMITY.html"
  - title: "Cinema 4D 2026 · Freeze · Radius"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLPROXIMITY-FIELDLAYER_PROXIMITY_FIELDS_GRP.html"
---

# Decay, Delay and Freeze modifier layers

Control whether sampled weights fade, lag behind a change or spread to neighbors over successive frames.

- Enable Fields on a Vertex Map or use **Plain → Fields**. Add a Spherical Field and move it across samples. Insert the modifier above the field it should process.

- **Decay → Maximum** captures a rise quickly and releases it slowly. At 100% Effect Strength a peak can persist. Minimum reverses which extremes are retained.

![Decay (Peak → Fade) · Delay (Spring) · Freeze (Grow + Radius)](./assets/controls.svg)

- **Delay** filters both rising and falling values. Smooth damps the change, Spring adds oscillation. This layer filters its input before the effector transforms clones.

- For **Freeze → Grow**, set Radius large enough to reach adjacent samples. Average blends neighboring values. Clear the stored state and play from the start after changing spacing.
