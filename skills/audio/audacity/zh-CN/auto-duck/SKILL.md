---
name: audacity-auto-duck
title: "自动回避的轨道顺序与渐变时序"
description: "用下方未选中的控制轨衰减上方选中轨，并跨过短暂停顿。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["自动回避", "回避量", "最大停顿"]
sources:
  - title: "Audacity Manual · Auto Duck"
    url: "https://manual.audacityteam.org/man/auto_duck.html"
  - title: "Audacity Manual · Effect Menu"
    url: "https://manual.audacityteam.org/man/effect_menu.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 自动回避的轨道顺序与渐变时序

紧贴选中轨组下方的第一条未选中轨道控制回避。控制轨本身保持原样。

1. 将要压低的轨道相邻排列，把同步的控制轨放在它们**正下方**。只在上方各轨选取处理时段。

2. 选择 `效果器 > 音量与压缩 > 自动回避`。将 `阈值`（默认 −30 dB RMS）设在控制轨停顿与有效声音的电平之间。超过阈值时上轨被压低。

3. `回避量` 决定上轨的增益变化。默认 −12 dB 约保留原振幅的四分之一。

![上轨 · 已选 衰减目标，下轨 · 未选 控制信号超过阈值，上轨 · 结果 触发期间 −12 dB](./assets/diagram.svg)

4. 增大 `最大停顿` 可在短暂停顿中维持衰减。空隙至少要容纳淡出与淡入两段渐变，音量才会回升。

5. 外侧渐变在触发区间前开始或在其后结束。内侧渐变占用触发区间内部时间。拖动图中手柄可分别调整提前量与恢复时间。
