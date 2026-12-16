---
name: blender-studio-light-linking
title: "面光尺寸、灯光接收列表与阴影链接"
description: "用面光尺寸控制半影，分别指定直接受光物体与投影遮挡物。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["三点布光", "面光", "灯光链接", "灯光排除", "轮廓光"]
sources:
  - title: "Blender 4.5 · 灯光物体"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/lights/light_object.html"
  - title: "Blender 4.5 · 灯光链接"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/lights/light_linking.html"
  - title: "Blender Guru · Blender 4.0 Donut Tutorial — Lighting"
    url: "https://www.blenderguru.com/posts/blender-4-beginner-donut-tutorial"
---

# 面光尺寸、灯光接收列表与阴影链接

光源相对受光面的视角大小决定阴影软硬，链接列表决定哪些物体参与直接照明。

- 物体模式按 **Shift+A → 灯光 → 面光**。灯距不变时，在灯光数据增大 **尺寸** 可拓宽反射与半影。

- **Shift+D** 复制可独立设置的灯光。尺寸和灯距相同时，**100 W** 主光与 **25 W** 补光功率比为 4∶1，照度还受入射角影响。

- 选 **矩形** 分别控制长宽，转动长轴可改变条形高光的方向。

![俯视灯位 · 主光 · 100 W · 补光 · 25 W · 轮廓光 · 60 W · 摄像机](./assets/setup-studio.svg)

- 使用 Cycles，先选接收物体，按住 Shift 最后选发光体。按 **Ctrl+L → 链接接收器到发光体 → 包括**，也可用 **F3** 搜索。

- 在发光体的 **物体属性 → 着色 → 灯光链接** 从大纲视图拖入其他接收物体。只有包含项时，仅列表成员接收该灯的直接光。

- 仅有排除项时，其余物体均可受光。**阴影链接** 单独控制遮挡物，间接反弹光仍可能到达未链接表面。

![直接受光范围 · 全部接收物体 · 列表成员 · 无直接轮廓光](./assets/result-net.svg)
