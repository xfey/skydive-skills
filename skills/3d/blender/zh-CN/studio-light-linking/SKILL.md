---
name: blender-studio-light-linking
title: "三点布光与轮廓光的灯光链接"
description: "用三盏面光塑造产品体积，通过灯光链接让轮廓光只照主体。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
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

# 三点布光与轮廓光的灯光链接

以 40 厘米高的产品为例，摄像机在六点钟方向。下列功率以较暗的世界环境、约 1 米灯距为起点。

1. 按 **Shift+A → 灯光 → 面光** 在八点钟方向布主光，俯角约 **35°**，对准主体。先设 **尺寸 0.8 m、功率 100 W**，在渲染视图看反射。
2. 按 **Shift+D** 复制到四点钟方向作补光，重新对准主体，设 **25 W**，逐渐加亮到暗面能看清纹理。
3. 在一点钟方向的主体后方加第三盏面光，设 **60 W**，形状选 **矩形**，约 **0.15 × 0.7 m**，转动灯光让条状反光落在外轮廓上。

![俯视灯位 · 主光 · 100 W · 补光 · 25 W · 轮廓光 · 60 W · 摄像机](./assets/setup-studio.svg)

4. 先选产品各部件，按住 Shift 最后选轮廓灯。执行 **Ctrl+L → 链接接收器到发光体 → 包括**，建立该灯的包含列表。
5. 打开该灯的`物体属性 → 着色 → 灯光链接`，可从大纲视图拖入其他部件。只有包含项时，背景不会直接接收这盏灯的光。
6. 若只想排除地板，就在接收列表中只保留地板并设为排除。遮挡物由 **阴影链接** 单独控制。

![直接受光范围 · 布景与产品 · 产品 · 无直接轮廓光](./assets/result-net.svg)
