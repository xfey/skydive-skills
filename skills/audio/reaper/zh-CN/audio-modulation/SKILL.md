---
name: reaper-audio-modulation
title: "用音频电平调制插件参数"
description: "把侧链电平区间映射到插件参数，并平滑参数响应。"
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["参数调制", "音频控制信号", "侧链"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 396"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=396"
  - title: "REAPER Videos · FX Chains for Parameter Modulation"
    url: "https://www.reaper.fm/videos.php#v3itkh9vQJE"
---

# 用音频电平调制插件参数

1. 打开接收轨 `Route`，设为四通道。将控制轨的音频 1/2 送到本轨 3/4，主信号仍走 1/2。

2. 动一下目标插件控件。在 **?** 的 `Main` 运行 `FX: Show parameter modulation/link for last touched FX parameter`。启用调制并设置基准值。

3. 启用 `Audio control signal (sidechain)`，选通道 3/4。若选 1/2，参数会跟随主信号自身变化。

![负向调制](./assets/diagram.svg)

4. 把输入上下限设在检测信号的有效电平区间。低于下限时取响应起点，高于上限时响应达到最大。

5. `Direction` 选负向可让输入越响、目标值越低。用 `Strength` 设最大变化量，弯曲响应线可改变弱信号的影响。

6. 增大 `Attack` 可减弱短峰的影响，增大 `Release` 可延缓恢复。若参数包络已启用，它会提供动态基准值。
