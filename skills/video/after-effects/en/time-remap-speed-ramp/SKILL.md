---
name: after-effects-time-remap-speed-ramp
title: "Time Remapping curves and frame interpolation"
description: "Map source time to composition time, shape speed changes and choose a frame blending method."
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

# Time Remapping curves and frame interpolation

A Time Remap key pairs a composition time with a source time. Moving a key changes when a source frame appears. Editing its value selects a different source frame.

1. Select the footage and press **Option+Cmd+T** (Windows **Alt+Ctrl+T**) for `Layer > Time > Enable Time Remapping`. Leave the automatic start and end keys in place.

2. Click the diamond beside **Time Remap** at each speed boundary. Drag those keys horizontally in the Timeline to redistribute duration while preserving the sampled source times.

![Source frames 24 and 36 move to composition frames 12 and 60](./assets/mapping.svg)

3. Press **Shift+F3** and choose **Edit Value Graph**. Speed equals change in source time divided by elapsed comp time. At equal frame rates, stretching **12** source frames over **48** comp frames gives **0.25×** playback.

4. Select transition keys and choose `Animation > Keyframe Interpolation > Temporal Interpolation > Continuous Bezier`. Adjust paired handles for a smooth slope. Rising sections advance, horizontal sections freeze and falling sections reverse playback.

![Continuous tangents round the two joins without reversing source time](./assets/ramp.svg)

5. Choose `Layer > Frame Blending > Pixel Motion` and turn on **Enable Frame Blending** in the Timeline. **Pixel Motion** estimates new frames from motion vectors. **Frame Mix** blends adjacent frames and avoids vector distortion near occlusions.
