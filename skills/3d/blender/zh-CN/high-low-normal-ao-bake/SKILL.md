---
name: blender-high-low-normal-ao-bake
title: "Cycles 所选物体到活动物体烘焙、罩体投射与图像目标"
description: "指定活动图像，调整投射罩体，在 Cycles 中分别输出法线和环境光遮蔽贴图。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["烘焙", "所选物体到活动物体", "罩体", "法线贴图", "环境光遮蔽"]
sources:
  - title: "Blender 4.5 · 渲染烘焙"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/cycles/baking.html"
  - title: "Blender 4.5 · 法线贴图着色器节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/vector/normal_map.html"
  - title: "Blender 5.0 · 渲染烘焙"
    url: "https://docs.blender.org/manual/zh-hans/5.0/render/cycles/baking.html"
---

# Cycles 所选物体到活动物体烘焙、罩体投射与图像目标

高低模在世界空间重合。低模使用交付时的平滑方式、三角划分和不重叠 UV。

- 选 **Cycles**。低模每个材质都加一个未连接的 **图像纹理**，共用一张新建的 **2048²** 图 **N_low**，设 **非色彩**，在各材质中最后选中该节点。

- 物体模式先选高模，按住 Shift 最后选低模。`渲染 → 烘焙`选 **法向**，空间用切线，勾选 **所选物体 -> 活动物体**，输出到图像纹理。

- 启用 **罩体**。浮雕凸出 2 毫米可试 **罩体挤出 0.003 m**。狭缝处可复制低模，编辑模式按 **Option+S**（Windows **Alt+S**）向外扩，保持拓扑和面顺序一致，指定为 **罩式物体**。

![向内投射 · 凸起穿出罩体 · 罩体包住细节](./assets/setup-cage.svg)

- 编辑罩体后重新先选高模、最后选低模，保持罩体未选中。UV 预留足够空间，设 **边距 → 尺寸 8 像素**，点 **烘焙**，在图像编辑器用`图像 → 另存为`保存 **N_low**。

- 把每个活动目标节点换成新图 **AO_low**，设 **非色彩**。关闭无关物体的渲染可见性，避免额外遮蔽。类型改 **环境光遮蔽**，保持选择顺序，重新烘焙并单独保存。

- 低模接回 **N_low → 法线贴图 → 原理化 BSDF · 法向**。黑色漏烘处局部撑开罩体，串入相邻细节则收紧罩体或分件烘焙。

![分开烘焙目标 · N_low · AO_low · BSDF · 法向](./assets/result-net.svg)
