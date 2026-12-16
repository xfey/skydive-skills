---
name: blender-triplanar-box-mapping
title: "方框投影的轴向混合与纹理坐标共享"
description: "颜色与高度贴图共用物体空间坐标，混合三个投影方向，弱化转角接缝。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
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

# 方框投影的轴向混合与纹理坐标共享

方框投影按表面法向混合三个平面映射。灰度高度可直接驱动凹凸，无需 UV 切线基底。

- 物体模式按 **Ctrl+A → 缩放**。在着色器编辑器按 **Shift+A** 添加 **纹理坐标、映射、图像纹理**。

- 连接 **物体 → 映射 · 矢量 → 图像纹理 · 矢量**。映射类型用 **点**，缩放设 **(2, 2, 2)**，每局部单位重复两次。

- 载入颜色图，**投影** 选 **方框**，扩展方式选 **重复**。颜色接 **原理化 BSDF · 基础色**。

![三个投影方向 · XY · 顶面 · XZ 与 YZ · 侧面](./assets/setup-box.svg)

- 观察斜面，把 **混合** 从 **0** 提至 **0.2–0.35**。棱线上出现双影就调低。

- 复制纹理，载入高度图并设 **非色彩**，接回同一映射输出。颜色接 **凹凸 · 高度**，凹凸的法向输出接 BSDF 法向，**距离** 先试 **0.002 m**。

- 跨物体连续映射时，各材质的 **纹理坐标** 都指定同一空物体。移动它即可统一调整投影。

![共用坐标 · 矢量 · 基础色 · 凹凸 · 高度](./assets/result-net.svg)
