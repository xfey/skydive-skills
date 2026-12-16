---
name: capcut-match-camera-color
title: "Color match and selective attribute transfer"
description: "Choose a reference frame for Color match, refine mixed lighting and transfer the correction without copying transforms."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [Color match, reference frame, Paste attributes, white balance, multicam]
sources:
  - title: "Step-by-Step Guide: AI Color Match in CapCut PC | How to Copy Movie Color Grading Using Screenshot · Creative Suite Tutorials"
    url: "https://www.youtube.com/watch?v=6zZlVTEsn7o"
  - title: "新手视频调色外挂：一键色彩匹配【剪映教程】 · JimChannel"
    url: "https://www.youtube.com/watch?v=cIzFgwm2YKg"
  - title: "How to Copy and Paste Attributes on CapCut | Mac & PC · Junius Ong"
    url: "https://www.youtube.com/watch?v=LjzmxUGI8XM"
  - title: "20241007 #剪映 #複製屬性 · Gary Kan"
    url: "https://www.youtube.com/watch?v=uSsIe38QirQ"
---

# Color match and selective attribute transfer

Match target B to reference A under comparable lighting. Use a neutral region visible in both to separate white balance differences from changes in scene color.

1. Balance A with `Adjust > Basic`. Pick a frame with representative exposure and stable lighting. Avoid transitions, clipped highlights and temporary color casts.

2. Select B, open **Color match** in **Adjust**, choose A’s frame as the reference and apply. If your build takes an image, use the player’s **Export still frame** on A.

![Both B shots share a grade but keep different scale settings](./assets/tracks.svg)

3. Reduce match strength if neutrals shift. Step across the cut with **← / →**. Refine blue/yellow differences with **Temp** and green/magenta differences with **Tint**.

4. Right-click B and **Copy attributes**. Select the remaining B clips under the same light, choose **Paste attributes**, and tick only **Adjust**. If the match itself is omitted, repeat it using the same reference.

![Cool cast and matched neutral tones](./assets/before-after.png)
