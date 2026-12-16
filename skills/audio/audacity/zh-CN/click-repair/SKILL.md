---
name: audacity-click-repair
title: "消除咔嚓声、采样修复与削波重建"
description: "根据波形区分散布的尖峰、局部采样损伤与削平的峰顶。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["消除咔嚓声", "修复", "削波失真修复"]
sources:
  - title: "Audacity Manual · Click Removal"
    url: "https://manual.audacityteam.org/man/click_removal.html"
  - title: "Audacity Manual · Repair"
    url: "https://manual.audacityteam.org/man/repair.html"
  - title: "Audacity Manual · Clip Fix"
    url: "https://manual.audacityteam.org/man/clip_fix.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 消除咔嚓声、采样修复与削波重建

三个效果都在 `效果器 > 噪音移除与修复` 下。损伤类型决定选区长度。

1. 处理分散脉冲时选择**超过 4096 个采样点**，打开 `消除咔嚓声`。选区太短会缺少检测所需的上下文。

2. 降低 `阈值（越低越敏感）` 可检测较弱尖峰。加大 `最大尖脉冲宽度 (越高越敏感)` 可覆盖更宽的尖峰，留意误判正常起音。

3. 单处损伤放大到采样级，只选损坏部分，**最多 128 个采样点**（48 kHz 下约 2.67 ms）。`修复` 根据邻近音频插值。

![消除咔嚓声 超过 4096 点，修复 最多 128 点，削波失真修复 估算缺失峰顶](./assets/diagram.svg)

4. 至少一侧要保留完整采样。在拉伸片段上用 `修复` 前先渲染拉伸结果。

5. 平顶波形用 `削波失真修复`。`剪切阈值（%）` 定位接近最大振幅的采样。默认衰减 9 dB，为估算峰顶留出空间。
