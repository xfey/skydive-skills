---
name: ableton-live-modulators
title: "LFO、Envelope Follower 与 Shaper 映射"
description: "用周期振荡、输入电平或手绘折点曲线驱动映射参数。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Max for Live", "LFO", "Envelope Follower", "Shaper"]
sources:
  - title: "Ableton · Live 12 · Max for Live 装置"
    url: "https://www.ableton.com/zh-cn/live-manual/12/max-for-live-devices/"
---

# LFO、Envelope Follower 与 Shaper 映射

在浏览器中按名称搜索 Max for Live 装置。按希望驱动参数的信号类型选择调制器。

1. 点击 `Map` 后单击 Live 参数。展开映射列表可分配最多 **8** 个目标。点击 × 清除单项分配。

2. 分别指定各目标的作用范围。在 `LFO` 选择波形，设置赫兹或同步 `Rate` 和 `Depth`，用 `Phase` 移动周期起点。

3. 将 `Envelope Follower` 放在信号源轨道。`Gain` 控制灵敏度，`Rise` 和 `Fall` 平滑起落，`Delay` 按时间或节拍延后。

![三种调制来源](./assets/diagram.svg)

4. 在 `Shaper` 单击添加折点，按住 **Shift** 单击删除，按住 **⌥**（**Alt**）拖动线段使其弯曲。

5. 用 `Grid` 和 `Snap` 划分节奏并吸附。`Jitter` 引入随机变化，`Smooth` 平滑突变。
