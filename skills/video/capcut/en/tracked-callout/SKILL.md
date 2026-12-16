---
name: capcut-tracked-callout
title: "Track a callout through a brief occlusion"
description: "Attach a text label to a moving detail and restart the track after an obstruction to prevent drift."
app: capcut
app_name: "CapCut Desktop"
category: video
lang: en
os: [macos, windows]
tags: [motion tracking, callout, text tracking, occlusion, drift]
sources:
  - title: "Motion Tracking Text for Moving Objects in Video"
    url: "https://www.capcut.com/create/motion-tracking-text-moving-objects-video"
  - title: "Motion Tracking in After Effects: Track Moving Objects with Ease"
    url: "https://www.capcut.com/resource/motion-tracking-after-effects"
  - title: "Text Motion Tracking in CapCut PC · Guidie"
    url: "https://www.youtube.com/watch?v=L_Tugj4VkAI"
  - title: "电脑剪映跟踪功能使用方法 · 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV1dmTEzmENy/"
---

# Track a callout through a brief occlusion

For a cyclist passing a tree, track a patch on the helmet. Keep the label above the helmet so the marker stays visible.

1. Use `Text > Add text` to make a label. Trim it to the first clear run, ending just before the tree covers the helmet. Park the playhead at the label’s first frame.
2. Select the **text clip**, open `Tracking > Motion tracking` and fit the yellow box around a contrasting decal. Keep the box inside the helmet so it excludes passing scenery.

![A tight tracking box targets the decal while the label stays offset](./assets/target.svg)

3. Set **Direction** to **Forward** and click **Start**. For a constant-size label, leave **Scale** off. If the label creeps toward the background, shorten the interval to the last reliable frame and track again.
4. Leave the label absent during full occlusion. Add a fresh text clip with the same styling on the first clear frame after the tree, reset the box on the decal and run **Forward** again.

![Two independent tracking passes separated by the hidden frames](./assets/passes.svg)
