---
name: logic-pro-tempo-curves
title: "Tempo points and curved ramps"
description: "Shape accelerations and decelerations between tempo events and remove a curve without losing endpoints."
app: logic-pro
app_name: "Logic Pro"
app_version: "11–13"
category: audio
lang: en
os: [macos]
tags: ["Tempo Track", "Tempo Curve", "Tempo List"]
sources:
  - title: "Apple · Logic Pro · Add and edit tempo points"
    url: "https://support.apple.com/guide/logicpro/add-and-edit-tempo-points-lgcpd20f7149/mac"
  - title: "Apple · Logic Pro · Create tempo curves"
    url: "https://support.apple.com/guide/logicpro/create-tempo-curves-lgcpf7cb8542/mac"
---

# Tempo points and curved ramps

A tempo point sets the rate from its musical position onward. A curve distributes intermediate values between two points.

1. Press **G** and enable `Tempo` in `Track > Global Tracks > Configure Global Tracks`. Expand the lane vertically for finer BPM control.

2. Use the Pencil at both ends of the change. For exact values **⌃⌥⌘-click** a position, enter BPM and press Return.

3. Drag a solid point vertically to change its tempo and horizontally to reposition the event. A step preserves the previous rate until the new event.

![Timing of a tempo change](./assets/diagram.svg)

4. Drag the hollow point above or below the second event vertically. Bend the ramp to concentrate the rate change near the beginning or the end.

5. **⇧-double-click** the Tempo track to see intermediate events in the Tempo List. Double-click the hollow point with the Pointer to remove just the curve.
