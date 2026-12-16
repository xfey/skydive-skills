---
name: obs-studio-alignment-snapping
title: "源吸附与像素对齐"
description: "用画布参考线吸附源，临时绕过吸附并按坐标定位。"
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: zh-CN
os: [macos, windows, linux]
tags: ["源对齐吸附", "吸附敏感度", "屏幕居中"]
sources:
  - title: "Keyboard Shortcuts"
    url: "https://obsproject.com/zh-cn/kb/keyboard-shortcuts"
  - title: "OBS Studio · frontend · zh-CN"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/zh-CN.ini"
---

# 源吸附与像素对齐

预览窗口会缩放画布以适应工作区。即使预览缩小，源的位置仍以画布像素为单位。

1. 在`设置 > 常规 > 源对齐吸附`中分别选择边缘、中心和其他源。提高`吸附敏感度`可扩大吸附距离。

2. 拖动项目内部可移动。拖动时按住 **⌘**（Windows/Linux 用 **Ctrl**）可暂时绕过吸附，无需更改设置。

3. 在预览中选中边框，轻按方向键可移动一个画布像素。对齐后锁定该行可避免误拖。

![画布边缘、中心和相邻源的三种吸附参考线](./assets/diagram.svg)

4. 按 **⌘D**（**Ctrl+D**）执行`变换 > 屏幕居中`。`水平居中`保留 Y 坐标，`垂直居中`保留 X 坐标。

5. 锚点在左上角且未旋转时，w × h 项目在 W × H 画布上的居中坐标为 **((W−w)/2, (H−h)/2)**。按 **⌘E**（**Ctrl+E**）输入。
