---
name: gimp-measure-straighten
title: "测量角度与校正裁切"
description: "按参考线校平，控制旋转后的图层边界。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["测量", "倾斜边缘", "角度校正", "裁切结果", "几何变换"]
sources:
  - title: "GIMP 3.0 — Measure"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-measure.html"
  - title: "GIMP 3.0 — 旋转"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-rotate.html"
---

# 测量角度与校正裁切

测量工具从线段计算旋转量，方向设置决定对齐哪条轴。

`工具 > 测量`

1. 沿已知水平或竖直边缘拖线。拉开端点距离可降低一像素位置误差造成的角度偏差。
2. 在状态栏读角度和距离，移动两端点细调。
3. 自动模式选择较近的轴。线段接近 45° 时可明确指定水平或竖直。

![倾斜边缘 · 角度校正 · 裁切结果](./assets/diagram.svg)

4. 选择变换目标和插值。可扩展边界、按原范围裁切，或裁到结果以排除空角。
5. 点**校正**。要按精确角度旋转，用 **Shift+R**，确认前定位旋转中心。
