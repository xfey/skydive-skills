---
name: after-effects-graph-editor-easing
title: "Graph Editor easing with Speed and Value Graphs"
description: "Set incoming and outgoing velocity, adjust influence handles and diagnose overshoot in the Value Graph."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Graph Editor, Easy Ease, Keyframe Velocity, Speed Graph, Value Graph, easing]
sources:
  - title: "Apply and control speed changes in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/speed-between-keyframes/speed.html"
  - title: "Animation basics in Adobe After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/animation-basics/animation-basics.html"
  - title: "School of Motion • Tutorial: Intro to the Graph Editor in After Effects"
    url: "https://schoolofmotion.com/blog/intro-to-the-graph-editor-in-after-effects"
---

# Graph Editor easing with Speed and Value Graphs

The Speed Graph plots rate of change. The Value Graph plots property values against time. Select a scalar property such as **Rotation (R)** to compare both views.

1. Select two or more keys. Apply `Animation > Keyframe Assistant > Easy Ease` with **F9** to set speed to **0** and influence to **33.33%** on both sides. **Shift+F9** eases only the incoming side.

2. Press **Shift+F3** to toggle the **Graph Editor**. Open **Choose Graph Type and Options > Edit Speed Graph**. Drag a handle vertically for speed and horizontally for influence.

3. For precise values select one key and press **Shift+Cmd+K** (Windows **Shift+Ctrl+K**) for **Keyframe Velocity**. With zero endpoint speeds, try **20%** outgoing influence and **65%** incoming influence on the next key to move peak speed earlier.

![Speed peaks earlier when the last key has more influence](./assets/speed.svg)

4. Switch to **Edit Value Graph** and enable **Show Reference Graph**. Steeper tangents mean faster change. A horizontal tangent indicates zero instantaneous speed.

5. If a value overshoots its target, pull the incoming handle level with the key or set the incoming speed to **0**. Move the key horizontally to change duration without changing the endpoint value.

![Value Graph with a level tangent and an overshooting curve](./assets/value.svg)
