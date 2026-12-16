---
name: reaper-punch-recording
title: "按时间选区或对象穿插录音"
description: "分别指定播放和补录范围，通过对象边缘找回多录的片段。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动穿插录音", "循环", "录音模式"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 65"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=65"
  - title: "REAPER Videos · Recording Modes (Punching)"
    url: "https://www.reaper.fm/videos.php#bjb8G6jnkUo"
---

# 按时间选区或对象穿插录音

1. 右键点走带栏录音按钮，或选 `Options > Record mode: time selection auto punch`。在编排区空白处拖出补录区间。

2. 若每轮需要听到前后文，关闭 `Options > Loop points linked to time selection`，在标尺上拖出更长的循环区，按 **R** 开启循环。

3. 让目标轨进入录音预备，在选区之前按 **⌘R**（**Ctrl+R**）开始。新录音显示在时间选区内。

![补录边界](./assets/diagram.svg)

4. 越过右边界后停止。在常规非破坏性录音下，向外拖动新对象边缘，可露出录音期间在选区前后采集的音频。

5. 要分段补录，选中已预备轨道上的目标对象，选 `Options > Record mode: auto-punch selected items`。各对象边缘就是补录边界。

6. 用 `Options > Overlapping recording behavior` 决定多轮录音如何叠放。切回 `Record mode: normal` 可录下整个区间。
