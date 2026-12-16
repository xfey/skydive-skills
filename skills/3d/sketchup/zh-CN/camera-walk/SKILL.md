---
name: sketchup-camera-walk
title: "相机视点高度、转动与漫游"
description: "相对表面放置相机，分别控制观察方向和行走速度。"
app: sketchup
app_name: "SketchUp"
app_version: "2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["定位相机", "转动相机", "漫游", "视点高度"]
sources:
  - title: "SketchUp · Walking through a Model"
    url: "https://help.sketchup.com/zh-cn/sketchup/walking-through-model"
  - title: "SketchUp · 查看模型"
    url: "https://help.sketchup.com/zh-cn/sketchup/viewing-model"
---

# 相机视点高度、转动与漫游

**相机 → 定位相机**（定位镜头）在单击的表面上方设置视点。在**视点高度**（平视高度）输入 `1600mm`，指定相对该表面的高度。

- 要指定视线，在相机位置按下并拖向目标。松开完成瞄准，再键入所需视点高度。

- 定位后自动激活**转动相机**（正面观察）。横拖转向，上下拖动俯仰，视点保持不动。环绕观察则围绕几何体转动。

![定位  ·  视点高度 · 漫游  ·  沿坡行走](./assets/controls.svg)

- **相机 → 漫游**从当前视点出发。向十字线上下拖动可前进或后退，离十字线越远速度越快，移回中心即可减速。

- 按住 **Shift** 改为升降，按住 **⌥**（Windows **Ctrl**）加速。正常漫游会沿坡面起伏，遇障碍停止。Windows 按住 **Alt** 可暂时穿墙。
