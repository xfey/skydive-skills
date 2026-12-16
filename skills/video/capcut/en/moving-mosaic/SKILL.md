---
name: capcut-moving-mosaic
title: "Local mosaic and blur with animated masks"
description: "Confine Mosaic or Blur to a compound clip and keyframe the mask through changes of speed and size."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Mosaic, Blur, mask keyframes, Circle, Invert]
sources:
  - title: "How to Blur a Moving Face in CapCut PC (Easy Tutorial) · Internet Things"
    url: "https://www.youtube.com/watch?v=SoNhzFWo8ro"
  - title: "电脑版剪映运动跟踪遮挡功能如何使用？分享手动跟自动两个方法。 · 国强极客"
    url: "https://www.youtube.com/watch?v=WWoJMBQpO5c"
  - title: "How To MOTION TRACK a MASK In CapCut PC · CapCut Made Simple"
    url: "https://www.youtube.com/watch?v=b6wbmA3aP3Y"
---

# Local mosaic and blur with animated masks

The upper copy supplies the pixels to obscure. The lower original stays sharp. Move the mask while both pictures stay registered.

1. Duplicate the shot directly above itself, align starts and mute the copy. Drag `Effects > Video effects > Mosaic` or **Blur** onto the copy. If it lands as a strip, trim it to that shot.

2. Select only the copy and effect, right-click **Create compound clip** and open `Video > Mask`. Choose **Circle** for rounded regions or **Rectangle** for straight edges.

![Mask position and size follow a moving region](./assets/comparison.svg)

3. Click the mask diamond at the start of the interval. Include a margin around the target and adjust mask position and size at changes of direction or scale. Keep the feather band outside the area requiring full coverage.

4. Step through the fastest crossing with **← / →** and add keys wherever an edge escapes. Use **Invert** only for the opposite effect, a sharp subject against blurred surroundings.

![Isolated mosaic with background preserved](./assets/before-after.png)
