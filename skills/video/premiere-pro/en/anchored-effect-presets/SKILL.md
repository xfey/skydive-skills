---
name: premiere-pro-anchored-effect-presets
title: "Effect Presets: Scale, Anchor To In Point and Anchor To Out Point"
description: "Choose how saved effect keyframes map to a target clip of a different duration."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["effect preset", "keyframes", "anchor to in point", "scale"]
sources:
  - title: "Create effect presets in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-effects/create-effect-presets.html"
  - title: "Apply effect presets in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/apply-video-effects/apply-effect-presets.html"
  - title: "Animate layers using Effect Controls in Premiere | Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/animate-layers-using-the-effect-controls-panel.html"
---

# Effect Presets: Scale, Anchor To In Point and Anchor To Out Point

Preset type controls timing. The values and interpolation of the saved effect travel with its keyframes.

1. Select a timeline clip and press **Shift+5** for **Effect Controls**. Enable the property stopwatch, move the playhead and change the value to add another keyframe.

2. Right-click a keyframe for **Temporal Interpolation > Ease In** to decelerate into it. **Cmd-click** (Windows **Ctrl-click**) effect headings to include several effects.

![Scale property with an eased final key](./assets/push.svg)

3. Choose **Save Preset** from the panel menu and name the preset. Under **Type**, **Scale** multiplies each time offset by target duration ÷ original duration. Doubling duration doubles the spacing.

4. **Anchor To In Point** preserves the first key’s offset from the head. **Anchor To Out Point** preserves the last key’s distance from the tail. Both retain spacing.

5. Open **Effects** with **Shift+7** and drag from **Presets** onto the target. A fixed effect such as **Motion** replaces its existing settings. A standard effect adds an instance.

![Timing modes when duration doubles](./assets/anchor.svg)
