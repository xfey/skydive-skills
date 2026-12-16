---
name: powertoys-mouse-crosshairs
title: "调整鼠标指针十字线和引导移动"
description: "突出显示单轴或双轴，并在中心为目标留出可见空间。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["鼠标实用工具", "鼠标指针十字线", "滑动光标"]
sources:
  - title: "鼠标实用工具 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/mouse-utilities"
  - title: "MousePointerCrosshairsProperties.cs · microsoft/PowerToys"
    url: "https://github.com/microsoft/PowerToys/blob/v0.102.3290/src/settings-ui/Settings.UI.Library/MousePointerCrosshairsProperties.cs"
---

# 调整鼠标指针十字线和引导移动

突出显示单轴或双轴，并在中心为目标留出可见空间。

1. 启用 **PowerToys 设置 > 鼠标实用工具 > 鼠标指针十字线**。按 **Win+Alt+P** 切换叠层。

2. 在**方向**选择水平、垂直或两者。启用固定十字线长度后输入像素值可缩短辅助线。

3. 增大**中心半径**可在指针周围留空。默认半径 20 像素，线宽 5 像素，不透明度 75%。

![十字线 — Win + Alt + P → 中心留空 — 半径 20 像素 → 滑动光标 — Win + Alt + .](./assets/diagram.svg)

4. 调整边框尺寸和颜色以增加对比度。可启用指针隐藏时自动隐藏十字线，避免覆盖全屏内容。

5. 用 **Win+Alt+.** 启动**滑动光标**。引导定位的移动速度和启动延迟可分别调整。按 **Esc** 或单击取消。
