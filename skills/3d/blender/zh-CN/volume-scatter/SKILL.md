---
name: blender-volume-scatter
title: "体积散射的密度、散射方向与吸收"
description: "限定介质范围，分别控制光学厚度与前向散射。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["体积散射", "体积吸收", "各向异性", "Cycles"]
sources:
  - title: "Blender 4.5 · 体积散射"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/shader/volume_scatter.html"
  - title: "Blender 4.5 · 体积吸收"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/shader/volume_absorption.html"
  - title: "Blender 4.5 · 世界环境"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/lights/world.html"
  - title: "Blender 4.5 · 体积(卷标)"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cycles/render_settings/volumes.html"
---

# 体积散射的密度、散射方向与吸收

散射改变光线方向，吸收减少光能。封闭体积可限制光在介质中传播的距离。

- Cycles 中选封闭网格。在着色器编辑器按 **Shift+A** 搜 **体积散射**，接 **材质输出 → 体积**。断开表面连接使边界不可见。

- 均匀白色散射的光学厚度与 **密度 × 距离** 成正比。体积线性尺寸加倍时，密度减半可维持相近衰减。

- 选用 Henyey-Greenstein 时，**各向异性 0** 向各方向均匀散射，正值偏向沿入射方向前进，负值偏向后向散射。

![入射光由左向右](./assets/controls.svg)

- 用 **相加着色器** 合并 **体积吸收** 和体积散射后接体积。增加吸收可压暗透射，同时保持散射系数不变。

- 密度有纹理变化时，调低 **渲染属性 → 体积 → 步进率 渲染**以增加采样。世界体积无限延伸，可能遮蔽环境照明。
