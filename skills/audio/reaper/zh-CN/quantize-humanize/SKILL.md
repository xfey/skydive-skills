---
name: reaper-quantize-humanize
title: "量化强度与人性化偏移"
description: "校正音符起点或终点，分别控制时序和力度的随机变化。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["量化", "人性化", "强度", "摇摆"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 261"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=261"
  - title: "REAPER Videos · Quantizing MIDI"
    url: "https://www.reaper.fm/videos.php#lyDSCKfr2uc"
---

# 量化强度与人性化偏移

1. 让 MIDI 编辑器获得焦点，选中音符按 **Q** 打开 `Edit > Quantize…`。范围选已选音符，保留其他 CC 事件。

2. `Use grid` 沿用编辑器网格，`Manual` 可另设量化分度。每拍三等分时选相应的三连音分度。

3. 选 `Position` 只移动起音并保留时值。量化音符末端会把松键位置移到网格线上，量化长度则对时值取整。

![向拍点移动一半](./assets/diagram.svg)

4. `Strength` 为 50% 时，晚 20 毫秒的音符会向目标提前 10 毫秒。确认前用 `Bypass` 比较预览与原演奏。

5. 按 **H** 打开 `Edit > Humanize…`。限定为已选音符。时间变化设零只随机化力度，力度变化设零只随机化时间。

6. 用 `Timing bias` 让随机结果偏向提前或滞后。确认前点 `New random seed` 重新生成一组变化。
