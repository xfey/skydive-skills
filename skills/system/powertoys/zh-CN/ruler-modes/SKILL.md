---
name: powertoys-ruler-modes
title: "用屏幕标尺测量边界和间距"
description: "在手动矩形、单轴测量与双轴自动测量之间切换。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["屏幕标尺", "边界", "间距"]
sources:
  - title: "屏幕标尺 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/screen-ruler"
---

# 用屏幕标尺测量边界和间距

在手动矩形、单轴测量与双轴自动测量之间切换。

1. 按 **Win+Ctrl+Shift+M**。可在 **PowerToys 设置 > 屏幕标尺 > 默认模式** 指定启动工具。

2. 按 **Ctrl+1** 选择**边界**并拖出矩形。按住 **Shift** 可保留多个框作比较，直到取消。

3. 按 **Ctrl+2** 选择**间距**。把指针置于空隙中，十字线会沿水平及垂直方向延伸到边缘。

![边界 — Ctrl + 1 → 间距 — Ctrl + 2 → 单轴 — Ctrl + 3 / 4](./assets/diagram.svg)

4. 用 **Ctrl+3** 只测水平距离，**Ctrl+4** 只测垂直距离。单击鼠标主键复制测量值。

5. 按 **Esc** 结束。跨不同缩放比例的显示器比较时，在附加度量单位中选**设备无关像素（DIP）**，与物理像素并列显示。
