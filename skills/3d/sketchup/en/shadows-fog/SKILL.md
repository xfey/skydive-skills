---
name: sketchup-shadows-fog
title: "Geographic shadows, entity flags and fog"
description: "Set solar time, separate casters from receivers and bracket visibility by distance."
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Shadows", "UTC", "Cast Shadows", "Receive Shadows", "Fog"]
sources:
  - title: "SketchUp · Casting Real-World Shadows"
    url: "https://help.sketchup.com/en/sketchup/casting-real-world-shadows"
  - title: "SketchUp · Inspecting an Entity"
    url: "https://help.sketchup.com/en/sketchup/inspecting-entity"
  - title: "SketchUp · Letting the Fog Roll into Your Model"
    url: "https://help.sketchup.com/en/sketchup/letting-fog-roll-your-model"
  - title: "SketchUp · I'm Unable to Set the North Angle for My Model"
    url: "https://help.sketchup.com/en/sketchup/im-unable-set-north-angle-my-model"
---

# Geographic shadows, entity flags and fog

**Window → Shadows** (Windows **Window → Default Tray → Shadows**) → **Show/Hide Shadows**. Use **File → Add Location** to set site coordinates and the true north offset for solar studies.

- Match **UTC** offset to local civil time on the chosen date, including daylight saving when applicable. Set **Date** and **Time**. A one-hour offset error shifts the entire sun study.

- **Light** and **Dark** change tonal balance. **Use Sun for Shading** retains directional face lighting with cast shadows off. **On Faces** and **On Ground** control receiving surfaces globally.

![Cast and receive · Fog  ·  onset to zero visibility](./assets/controls.svg)

- In **Entity Info** expand the available flags. Clear **Cast Shadows** to remove the selected entity’s shadow on others. Clear **Receive Shadows** where available to suppress shadows landing on it.

- Open **Fog → Display Fog**. The left **Distance** handle marks the start of haze, the right marks zero visibility. Bring them closer to make a steeper fade. Reassess after zooming.

- In **Scenes**, save **Shadow Settings** for sun and time, and **Style and Fog** for haze. Use separate scenes to compare times at a fixed camera location.
