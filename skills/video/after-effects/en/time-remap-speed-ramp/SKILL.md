---
name: after-effects-time-remap-speed-ramp
title: "Ramp into slow motion without stopping the shot"
description: "Map source frames to new beats with Time Remap, smooth the speed changes and interpolate missing frames."
app: after-effects
app_name: "Adobe After Effects"
app_version: "2025+"
category: video
lang: en
os: [macos, windows]
tags: [Time Remapping, speed ramp, Value Graph, Pixel Motion, Frame Blending]
sources:
  - title: "Time-stretching and time-remapping"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/time-stretching-and-time-remapping/time-stretching-time-remapping.html"
  - title: "Keyframe interpolation in After Effects"
    url: "https://helpx.adobe.com/after-effects/desktop/animate-in-after-effects/animation-keyframes/keyframe-interpolation.html"
  - title: "School of Motion • Quick Tip: Time Remapping in After Effects"
    url: "https://schoolofmotion.com/blog/time-remapping-in-after-effects"
  - title: "Video Copilot • Time Remapping"
    url: "https://www.videocopilot.net/basic/06"
---

# Ramp into slow motion without stopping the shot

Use a four-second **24 fps** clip in a matching composition, starting at zero. Stretch twelve source frames across two seconds while keeping the cut at four seconds.

1. Select the footage and press **Option+Cmd+T** (Windows **Alt+Ctrl+T**) for `Layer > Time > Enable Time Remapping`. Leave the automatic start and end keys in place.
2. With the original timing intact, add **Time Remap** keys at frames **24** and **36** using the diamond beside the property. Drag the second interior key to **60**, then the first to **12**. Drag horizontally in the Timeline to preserve source times.

![Source frames 24 and 36 move to composition frames 12 and 60](./assets/mapping.svg)

3. Press **Shift+F3** and choose **Edit Value Graph**. The slope is playback speed. The three linear sections average **2×**, **0.25×** and **1.67×**.
4. Select the two interior keys, choose `Animation > Keyframe Interpolation` and set **Temporal Interpolation** to **Continuous Bezier**. Adjust each pair of handles to follow the shallow middle slope at both joins. Keep the curve rising. A horizontal stretch freezes the image and a falling segment reverses it.

![Continuous tangents round the two joins without reversing source time](./assets/ramp.svg)

5. On the footage choose `Layer > Frame Blending > Pixel Motion` and turn on **Enable Frame Blending** in the Timeline. If crossing limbs warp, try **Frame Mix** instead. For a precomp, apply the retime and blending to the footage inside.
