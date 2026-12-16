---
name: capcut-auto-reframe-vertical
title: "Auto reframe and manual 9:16 tracking"
description: "Convert 16:9 footage to 9:16, correct drift with Position keys and use canvas fill when cropping removes essential content."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Auto reframe, "9:16", vertical, Position, canvas blur]
sources:
  - title: "CapCut Auto Reframe: Resize & Optimize Video Content"
    url: "https://www.capcut.com/tools/auto-reframe"
  - title: "How to Use Auto Reframe in CapCut PC Pro in 2026 · The Question Station"
    url: "https://www.youtube.com/watch?v=N9WSu5Ef7XI"
  - title: "我如何用剪映智能裁剪，3秒完成横竖屏转换？ · AI Toolbox"
    url: "https://www.youtube.com/watch?v=pzd9-5MP0BM"
  - title: "How to Blur Background in CapCut Like an Expert | Easy Guide"
    url: "https://www.capcut.com/resource/how-to-blur-background-in-capcut"
---

# Auto reframe and manual 9:16 tracking

At full height, a 9:16 crop retains about **32%** of a 16:9 source’s width. Split where the target changes so each interval can follow independently.

1. Split the source with **Cmd+B** (Windows **Ctrl+B**). Enable `Video > Auto reframe`, choose **9:16** and click **Apply**. Lower **Camera moving speed** for smoother travel or raise it to reduce tracking lag.

2. Set the player **Ratio** to **9:16**. Where automatic framing loses the target, disable it on that interval or replace that segment with the corresponding original range.

![Moving vertical crop versus fitting the full source width](./assets/comparison.svg)

3. Under `Video > Basic > Transform` scale to fill the height. Add **Position** keys at the endpoints of the move. Adjust X at changes in direction to keep the target inside the crop.

4. To preserve the full source width, fit it to the canvas and enable `Video > Basic > Canvas > Blur` on the main clip. Position text after framing.

![Landscape framing and portrait extraction](./assets/before-after.png)
