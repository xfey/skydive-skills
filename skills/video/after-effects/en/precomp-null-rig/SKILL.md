---
name: after-effects-precomp-null-rig
title: "Build a reusable lower third with a precomp and null"
description: "Keep staggered title animation inside a precomp, position the group around a null pivot and branch an independent version."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Pre-compose, Null Object, Parent & Link, lower third, nesting, pivot]
sources:
  - title: "Precomposing, nesting, and pre-rendering After Effects compositions"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-compositions/precomposing-and-nesting/precomposing-nesting-pre-rendering.html"
  - title: "Adjust layer properties in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/work-with-layers/layer-properties/layer-properties.html"
  - title: "School of Motion • A Guide to Precomposing in After Effects"
    url: "https://schoolofmotion.com/blog/precomposing-in-after-effects"
---

# Build a reusable lower third with a precomp and null

For a nameplate with a sliding bar and delayed type, keep the entrance timing local. Use a separate pivot to place the whole graphic in different shots.

1. Select the bar, name and role layers. Press **Shift+Cmd+C** (Windows **Shift+Ctrl+C**) for `Layer > Pre-compose`. Choose **Move all attributes into the new composition** and name it **Plate A**.
2. In the outer composition create `Layer > New > Null Object` with **Shift+Option+Cmd+Y** (Windows **Shift+Alt+Ctrl+Y**). Name it **Pivot**. At the settled frame, move the null’s anchor cross to the bar’s left edge using **Position (P)**.
3. Drag Plate A’s **Parent & Link** pick whip to Pivot without modifiers to preserve placement. Animate Pivot’s **Scale (S)** or **Rotation (R)**. Fade Plate A with **Opacity (T)** because child layers do not inherit parent opacity.

![The outer pivot drives the precomp while the three entrance tracks keep their offsets](./assets/hierarchy.svg)

4. For a second name, select **Plate A in the Project panel**, press **Cmd+D** (Windows **Ctrl+D**) and rename the new composition **Plate B**. Edit its text.
5. In the second shot select the original precomp layer. **Option-drag** Plate B from Project onto it (Windows **Alt-drag**) to replace the source while preserving the layer’s parent and keyframes. Duplicating only a Timeline layer would keep both names linked.

![Timeline copies share a source while a duplicated project item can hold a different name](./assets/sources.svg)
