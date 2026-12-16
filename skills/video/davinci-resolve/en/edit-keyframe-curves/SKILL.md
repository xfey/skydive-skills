---
name: davinci-resolve-edit-keyframe-curves
title: "Edit Keyframes panel and Bézier curve timing"
description: "Filter animated parameters, move grouped diamonds and control acceleration independently of endpoint values."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Keyframes", "Curve Editor", "Transform", "easing"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1108–1120"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1108"
---

# Edit Keyframes panel and Bézier curve timing

The Keyframe Editor aligns changes in time. The Curve Editor also shows each parameter’s value and slope, which represents its rate of change.

1. On Edit (**Shift+4**), select a clip. At the first frame of the move click the diamond beside `Inspector > Video > Transform > Zoom`. Move the playhead and change Zoom to create a second key.

2. Open `Keyframes` above the timeline. From the Parameters options menu choose `Display Parameters with Keyframes`. Expand Transform to separate Zoom and Position.

3. Drag the group diamond to move coincident keys together. Drag a child diamond to offset one parameter. With the curve editor open, **Cmd+←/→** (Windows **Ctrl+←/→**) nudges selected keys.

![Linear slope and eased tangents between equal endpoints](./assets/diagram.svg)

4. In Curve Editor select the points and choose `Linear` for constant change or `Ease In and Out` for gradual acceleration and deceleration.

5. Extend horizontal handles to prolong the slow section. A handle that pulls the curve past an endpoint creates overshoot even if both key values are correct.
