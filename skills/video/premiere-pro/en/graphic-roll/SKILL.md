---
name: premiere-pro-graphic-roll
title: "Graphic Roll: Offscreen Bounds, Preroll and Easing"
description: "Control vertical travel, stationary intervals and acceleration without position keyframes."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["Roll", "credit roll", "preroll", "postroll", "Properties"]
sources:
  - title: "Create credit rolls in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-text-images/insert-images-and-graphics/create-credit-rolls.html"
  - title: "Edit vector graphics with Vector Motion in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/add-video-effects/commonly-used-effects/edit-vector-graphics-using-vector-motion-effect.html"
---

# Graphic Roll: Offscreen Bounds, Preroll and Easing

Roll moves the graphic vertically over its timeline duration. Text height and available movement time determine average speed.

1. Create a multiline graphic with **T**. Deselect its individual layers in **Program Monitor**, select the graphic clip in the timeline and open **Window > Properties**.

2. Enable **Roll**. Use the blue scrollbar in **Document View** to edit offscreen content without changing the playhead position.

3. **Start Offscreen** starts below the frame. **End Offscreen** clears the top. Disable either option to leave that endpoint visible.

![Vertical motion over clip time](./assets/controls.svg)

4. Enter **Preroll** and **Postroll** as stationary time at each end. Moving time equals clip duration minus these two intervals. Extend the clip to slow the roll.

5. Set **Ease In** and **Ease Out** to ramp into and out of motion. Leave both at zero for constant speed. **Soften** smooths the appearance of moving text.
