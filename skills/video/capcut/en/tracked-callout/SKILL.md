---
name: capcut-tracked-callout
title: "Motion tracking, anchor selection and reacquisition"
description: "Set the tracking box, direction and scale behavior for a text layer, then restart tracking after occlusion."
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

# Motion tracking, anchor selection and reacquisition

The tracking box defines which image detail drives the motion. The label’s starting position sets its offset from that detail.

1. Create a label with `Text > Add text`. Trim the text clip to a continuous interval of visibility. For forward tracking place the playhead on its first clear frame.
2. Select the **text clip** and open `Tracking > Motion tracking`. Resize the yellow box around a high-contrast detail that stays on the subject. Exclude background motion and position the label separately.

![Tracking box covers the anchor while the label stays offset](./assets/target.svg)

3. Set **Direction** to **Forward** and click **Start**. Disable **Scale** for constant label size. If the track drifts, end the interval on the last reliable frame and track that section again.
4. Leave fully occluded frames unmarked. Start a second text clip on the first clear frame, match its style and offset, reset the box on the same feature and run **Forward** again.

![Two tracking intervals separated by full occlusion](./assets/passes.svg)
