---
name: cinema-4d-motion-clips
title: "运动剪辑片段、过渡与枢轴对象"
description: "把层级动画复用为非线性片段，并在混合处对齐根运动。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["非线性动画", "运动源", "运动剪辑片段", "枢轴"]
sources:
  - title: "Cinema 4D 2026 · Add Motion Clip"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/36839.html"
  - title: "Cinema 4D 2026 · Timeline Motion Mode"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/36876.html"
  - title: "Cinema 4D 2026 · Pivot"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OPIVOT.html"
  - title: "Cinema 4D 2026 · Motion System"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/33015.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 运动剪辑片段、过渡与枢轴对象

把层级动画复用为非线性片段，并在混合处对齐根运动。

- 选择动画根对象，执行 **⇧C → 添加运动剪辑片段**。设定源区间和包含的层级。运动剪辑系统标签将对象与运动层关联。

- 在**时间线 → 运动剪辑模式**将运动源拖到层上创建片段实例。拖中部移动，缩放选中时间范围可改时长。

![运动源 (记录轨迹) → 运动剪辑片段 (重叠区) → 枢轴 (根偏移)](./assets/controls.svg)

- 在同层重叠相邻片段以交叉混合。重叠越长，过渡帧越多。先在过渡区对齐相同姿态，再调混合曲线。

- 给后一个片段指定**枢轴**。关闭绿色勾选，把枢轴移到共有接触点，再启用并移动或旋转片段以对齐。
