---
name: cinema-4d-camera-calibration
title: "摄像机矫正与安全框"
description: "根据静帧中的平行边还原透视，在输出画框中核对构图。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["摄像机矫正", "网格", "定点", "安全框"]
sources:
  - title: "Cinema 4D 2026 · Camera Calibrator · Image"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAMERAMAPPING-CM_GROUP_IMAGE.html"
  - title: "Cinema 4D 2026 · Camera Calibrator · Calibrate"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TCAMERAMAPPING-CM_GROUP_CALIBRATE.html"
  - title: "Cinema 4D 2026 · Viewport · Safe Frames"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DBASEDRAW-BASEDRAW_GROUP_SAFE_FRAMES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 摄像机矫正与安全框

根据静帧中的平行边还原透视，在输出画框中核对构图。

- 选摄像机，按 **⇧C** 添加摄像机矫正。在图像页载入参考，匹配渲染宽高比。布置辅助线时启用该摄像机。

- 用**矫正 → 添加线**对齐至少两条空间平行的边。**⇧+单击**在红 X、绿 Y、蓝 Z 和未分配灰色间循环。再标定另一轴。

![网格 (平行线组) → 定点 (已知长度) → 安全框 (渲染、动作与标题)](./assets/controls.svg)

- 用网格标出垂直方向。在已知世界坐标处添加定点并为量过的边填入已知长度。矫正状态分别显示朝向、焦距与位置的解算情况。

- 在视窗按 **⇧V → 安全框**。渲染安全框显示输出范围，动作和标题安全框提供内缩参考。着色不透明度只影响视窗外围。
