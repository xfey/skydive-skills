---
name: ableton-live-sampler-zones
title: "Sampler 采样层与 Simpler 转换"
description: "按键盘、力度和选择器位置分配多重采样，用 Round Robin 轮换采样层。"
app: ableton-live
app_name: "Ableton Live"
app_version: "12.x"
category: audio
lang: zh-CN
os: [macos, windows]
tags: ["Sampler", "区域", "Round Robin", "Simpler"]
sources:
  - title: "Ableton · Live 12 · Live 乐器参考"
    url: "https://www.ableton.com/zh-cn/live-manual/12/live-instrument-reference/#sampler"
---

# Sampler 采样层与 Simpler 转换

需要 Warp 或切片时使用 Simpler。Sampler 的区域编辑器能让一件乐器使用多个源采样。

1. 右键单击 Simpler 标题栏，选择 `Simpler -> Sampler` 转换预设。Sampler 无法复现 Simpler 的 Warp 或切片行为。

2. 打开 Sampler 的 `Zone`，将采样拖入采样层列表。切换到 `Key`，逐层拖动键盘区域边界。

3. 用 `Vel` 划分力度层，`Sel` 设置采样选择区域。三个区域的条件都满足时才触发该层。

![Sampler 的采样层选择](./assets/diagram.svg)

4. 打开 `Auto Select`，演奏时高亮匹配的层。`Lin/Pow` 将区域淡化切换为线性或恒定功率。

5. 开启 `RR`，连续触发时依次播放同一键盘区域中的采样层。关闭后恢复叠层播放。
