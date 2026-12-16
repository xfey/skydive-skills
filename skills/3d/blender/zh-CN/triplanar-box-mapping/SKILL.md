---
name: blender-triplanar-box-mapping
title: "用方框投影做三平面石材贴图"
description: "颜色与高度贴图共用物体空间坐标，混合三个投影方向，弱化转角接缝。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["三平面映射", "方框投影", "图像纹理", "映射", "凹凸"]
sources:
  - title: "Blender 4.5 · 图像纹理"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/textures/image.html"
  - title: "Blender 4.5 · 映射节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/vector/mapping.html"
  - title: "Blender Guru · How to Texture in Blender"
    url: "https://www.blenderguru.com/posts/how-to-texture-in-blender-full-course"
---

# 用方框投影做三平面石材贴图

不规则岩石可直接使用无缝纹理，无需 UV。用灰度高度图表现跨投影面的起伏。

1. 给岩石应用缩放。在着色器编辑器按 **Shift+A** 添加 **纹理坐标、映射、图像纹理**。
2. 连接 **物体 → 映射 · 矢量 → 图像纹理 · 矢量**。映射类型用 **点**，缩放设 **(2, 2, 2)**，每局部单位重复两次。
3. 载入颜色图，**投影** 选 **方框**，扩展方式选 **重复**。颜色接 **原理化 BSDF · 基础色**。

![三个投影方向 · XY · 顶面 · XZ 与 YZ · 侧面](./assets/setup-box.svg)

4. 观察斜面，把 **混合** 从 **0** 提至 **0.2–0.35**。棱线上出现双影就调低。
5. 复制纹理，载入高度图并设 **非色彩**，接回同一映射输出。颜色接 **凹凸 · 高度**，凹凸的法向输出接 BSDF 法向，**距离** 先试 **0.002 m**。
6. 多块石板要连续拼纹时，各材质的 **纹理坐标** 都指定同一空物体。移动它即可统一调整投影。

![共用坐标 · 矢量 · 基础色 · 凹凸 · 高度](./assets/result-net.svg)
