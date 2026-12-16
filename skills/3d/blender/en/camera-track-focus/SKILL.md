---
name: blender-camera-track-focus
title: "Separate camera aim and depth of field"
description: "Use two empties to track a subject and pull focus between foreground and background without reframing."
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["camera", "Track To", "depth of field", "focus pull", "Empty"]
sources:
  - title: "Blender 4.5 · Cameras"
    url: "https://docs.blender.org/manual/en/4.5/render/cameras.html"
  - title: "Blender 4.5 · Track To Constraint"
    url: "https://docs.blender.org/manual/en/4.5/animation/constraints/tracking/track_to.html"
---

# Separate camera aim and depth of field

Keep a logo centered while shifting sharpness from the front label to a second product behind it.

1. At the logo add **Shift+A → Empty → Plain Axes** and name it **Aim**. Duplicate it as **Focus**. Keep both independent of the camera.
2. On the camera choose `Object Constraints → Add Object Constraint → Track To`. Target **Aim**, set **Track Axis −Z**, **Up Y**. Frame from an oblique angle to avoid roll near vertical.
3. In camera data set **Focal Length 70 mm**, enable **Depth of Field**, choose **Focus Object → Focus** and try **Aperture → F-Stop 2.8**.

![Two targets · −Z → Aim · Focus plane](./assets/setup-camera.svg)

4. At frame **1** place Focus on the label. Hover its **Location** in the **N** sidebar and press **I**. At frame **32** move it to the second product and key Location again.
5. Keep Aim fixed. Inspect the midpoint in Rendered camera view. Moving Focus across the same depth plane barely changes focus, so move it along camera depth.
6. Raise the f-number to **5.6** if the label falls out of focus too quickly. In the Graph Editor move the second key later for a slower transition.

![Focus pull · Frame 1 · near · Frame 32 · far](./assets/result-focus.svg)
