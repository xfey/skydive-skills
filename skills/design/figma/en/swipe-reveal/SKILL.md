---
name: figma-swipe-reveal
title: "Smart animate layer matching and On drag interactions"
description: "Match nested layers across frames, interpolate position and control the end of a drag transition."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [Smart animate, On drag, drag transition, Clip content, micro-interactions]
sources:
  - title: "Smart animate layers between frames"
    url: "https://help.figma.com/hc/en-us/articles/360039818874-Smart-animate-layers-between-frames"
  - title: "Prototype triggers"
    url: "https://help.figma.com/hc/en-us/articles/360040035834-Prototype-triggers"
  - title: "Play your prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360040318013-Play-your-prototypes"
---

# Smart animate layer matching and On drag interactions

**On drag** supplies the trigger. **Smart animate** interpolates changed properties of matching layers between two states.

- **Layer matching** — Use Quick Actions **Cmd+K** (Windows **Ctrl+K**) → **Frame selection** to group moving layers in a frame. Duplicate the top-level frame with **Cmd+D** (Windows **Ctrl+D**). Preserve the nested names and hierarchy.

- **Position** — In the destination change the moving layer’s **X** or **Y**. Leave stationary layers at the same coordinates. A negative X difference moves left.

- **Clip content** bounds the visible motion to the parent. Maintain the same stacking order in both frames if an upper layer should cover a lower one.

![Clipping holds the viewport fixed while a foreground layer changes X](./assets/offset.svg)

- **Prototype** (**Shift+E**) — Connect the drag target to the destination frame. Choose **On drag → Navigate to → Smart animate**. Connect the reverse direction separately.

- **Easing and duration** control the finish after release. Try **Ease out** at **200 ms**. If an element dissolves, hover over it in Prototype and check which counterpart highlights.

![Matching paths interpolate position while a renamed ancestor breaks the match](./assets/matching.svg)
