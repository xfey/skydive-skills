---
name: after-effects-graph-editor-easing
title: "Shape a fast launch and soft landing in the Graph Editor"
description: "Tune keyframe influence in the Speed Graph and use the Value Graph to catch unwanted overshoot."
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

# Shape a fast launch and soft landing in the Graph Editor

For a dial rotating **0° → 90° in one second**, place the fastest motion near the start and leave time for the needle to settle.

1. Press **R** and select the two **Rotation** keys. Apply `Animation > Keyframe Assistant > Easy Ease` with **F9**. Both endpoints now have zero speed and **33.33%** influence.
2. Press **Shift+F3**. In **Choose Graph Type and Options** choose **Edit Speed Graph**. Select only the first key and press **Shift+Cmd+K** (Windows **Shift+Ctrl+K**) for **Keyframe Velocity**.
3. Set **Outgoing Velocity** to **Speed 0°/sec**, **Influence 20%**. On the last key set **Incoming Velocity** to **0°/sec**, **65%**. The long left handle on the last key extends the deceleration.

![Speed peaks earlier when the last key has more influence](./assets/speed.svg)

4. Switch to **Edit Value Graph** and turn on **Show Reference Graph**. The steepest part of the angle curve coincides with peak speed. A flat tangent at 90° brings the dial to rest.
5. If the needle backs up, look for a crest above **90°**. Pull the last incoming handle level with its key or reset its incoming speed to **0**. Move the keys apart to lengthen the whole move.

![A rising angle curve compared with a crest that reverses direction](./assets/value.svg)
