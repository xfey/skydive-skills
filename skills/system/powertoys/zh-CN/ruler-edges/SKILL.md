---
name: powertoys-ruler-edges
title: "校准屏幕标尺边缘检测"
description: "控制阴影和渐变对测量的影响，并在冻结与实时采样间选择。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["屏幕标尺", "边缘检测", "像素容差"]
sources:
  - title: "屏幕标尺 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/screen-ruler"
---

# 校准屏幕标尺边缘检测

控制阴影和渐变对测量的影响，并在冻结与实时采样间选择。

1. 打开 **PowerToys 设置 > 屏幕标尺**。关闭连续捕获时只采样一帧，开启后可跟随变化的边缘，但会消耗更多资源。

2. 按 **Win+Ctrl+Shift+M**，再按 **Ctrl+2**。把十字线放在颜色均匀处，观察测量线的终点。

3. **边缘检测的像素容差**范围为 0–255。数值越大，允许的颜色差异越大，测量线可跨过较浅的阴影。

![低容差 — 较早停止 → 滚轮向上 — 每格增加 15 → 高容差 — 跨过阴影](./assets/diagram.svg)

4. 向上滚动每格增加 15，向下则降低。测量线越过目标边界时应降低容差。

5. 按颜色通道检测边缘时，每个通道分别与阈值比较。关闭时则比较各通道差值之和与阈值。
