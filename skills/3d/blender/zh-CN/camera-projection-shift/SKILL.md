---
name: blender-camera-projection-shift
title: "摄像机投影、传感器适配与镜头移位"
description: "计算视场角，设置正交取景范围，在不倾斜摄像机的情况下移动构图。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["摄像机", "传感器适配", "镜头移位", "正交比例"]
sources:
  - title: "Blender 4.5 · 摄像机"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cameras.html"
  - title: "Blender 4.5 · 摄像机视图"
    url: "https://docs.blender.org/manual/zh-hans/4.5/editors/3dview/navigate/camera_view.html"
---

# 摄像机投影、传感器适配与镜头移位

机位决定透视关系，固定机位时焦距改变视场角。

- 选摄像机，按 **Ctrl+小键盘 0** 设为活动摄像机，**小键盘 0** 切换摄像机视图。无小键盘时用 **F3 → 设置活动物体为摄像机**。

- 在 **摄像机数据 → 镜头** 选 **透视**。**传感器适配 → 水平** 时，水平视场角为 `2 × atan(传感器宽度 / (2 × 焦距))`。

- 宽 **36 mm**、焦距 **50 mm** 时约为 **39.6°**。输出宽高比改变时，水平适配保持横向范围，垂直适配保持纵向范围。

![投影光线](./assets/controls.svg)

- 保持机身水平，使竖线平行。用 **移位 Y** 调整上下构图，**移位 X** 调整左右构图，效果相当于对更大视场偏心裁切。

- 选择 **正交** 后用 **正交比例** 调取景范围。水平适配、方形像素时，比例 8 在 16∶9 下覆盖 8 × 4.5 场景单位。距离仍影响裁剪。
