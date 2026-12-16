---
name: cinema-4d-redshift-motion-blur
title: "运动模糊步数、快门角度与帧位置"
description: "分别控制曝光区间，以及描述曲线轨迹或网格形变所需的步数。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["运动模糊", "Redshift", "帧", "电影快门", "变换步数"]
sources:
  - title: "Redshift · Motion Blur - Advanced"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Motion+Blur+-+Advanced.html"
  - title: "Redshift · Redshift Camera Object"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Redshift_Camera_Object.html"
  - title: "Cinema 4D 2026 · Particle Group · Cache"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OFPGROUP-SIMULATION_CACHE_GROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 运动模糊步数、快门角度与帧位置

分别控制曝光区间，以及描述曲线轨迹或网格形变所需的步数。

- 按 **⌘B**（Windows **Ctrl+B**），启用 **Redshift → 高级 → 运动模糊**。电影快门曝光秒数为角度 ÷ 360 ÷ 帧率。24 fps 下 180° 对应 1⁄48 秒。

- 选择中心可对当前帧前后同时取样，偏移则平移曝光区间。渲染设置改动无效时检查相机覆写。

![帧 (24 fps) → 电影快门 (180° = 1⁄48 秒) → 变换步数 (曲线运动)](./assets/controls.svg)

- 高速旋转或弧线运动时提高**变换步数**。两个采样只能描述端点间直线。增加步数改善轨迹，但不延长曝光。

- 弯曲或蒙皮启用**变形模糊**，按需提高变形步数。逐顶点追踪需要额外内存。模拟粒子先缓存，拓扑变化时保留速度数据。
