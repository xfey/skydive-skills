---
name: davinci-resolve-fusion-spline-handles
title: "Fusion Spline Editor tangents and independent handles"
description: "Isolate animated channels, reshape Bézier tangents and separate incoming from outgoing motion."
app: davinci-resolve
app_name: "DaVinci Resolve"
app_version: "20"
category: video
lang: en
os: [macos, windows]
tags: ["Spline", "Bézier", "Smooth", "Independent Handles"]
sources:
  - title: "Blackmagic Design · DaVinci Resolve 20 Reference Manual · pp. 1476–1495"
    url: "https://documents.blackmagicdesign.com/UserManuals/DaVinci_Resolve_20_Reference_Manual.pdf#page=1476"
---

# Fusion Spline Editor tangents and independent handles

The Spline Editor plots time horizontally and a parameter value vertically. A flat tangent brings the rate of change to zero at the key.

1. In Fusion (**Shift+5**), use **Shift+Space** → `Transform`. Keyframe `Size` with the Inspector diamond. Move to another frame and change Size. Add a third value for an interior key.

2. Open `Spline`, enable only Transform’s Size curve and click `Zoom to Fit`. Drag a key horizontally for timing or vertically for value.

3. Select the middle key, right-click → `Smooth` or press **Shift+S**. Drag a handle to set slope. The opposite handle follows to maintain tangent continuity.

![A continuous tangent compared with a separate outgoing slope](./assets/diagram.svg)

4. **Cmd-drag** (Windows **Ctrl-drag**) one handle to break the link temporarily. To work this way throughout the graph right-click → `Options > Independent Handles`.

5. Choose `Linear` for a straight connection. With smooth tangents check extrema between keys. Pull a handle closer to its key to limit overshoot.
