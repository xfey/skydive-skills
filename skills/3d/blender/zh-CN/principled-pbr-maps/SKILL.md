---
name: blender-principled-pbr-maps
title: "用原理化 BSDF 连接金属度与糙度贴图"
description: "分离 ORM 通道，为颜色、数据和切线法线选择正确色彩空间，再接入原理化 BSDF。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["原理化 BSDF", "PBR", "ORM", "法线贴图", "非色彩"]
sources:
  - title: "Blender 4.5 · 原理化 BSDF"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/shader/principled.html"
  - title: "Blender 4.5 · 法线贴图着色器节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/vector/normal_map.html"
  - title: "Blender Guru · How to Texture in Blender"
    url: "https://www.blenderguru.com/posts/how-to-texture-in-blender-full-course"
---

# 用原理化 BSDF 连接金属度与糙度贴图

假设模型已展开 UV，已有 sRGB 反照率、OpenGL 法线和按遮蔽、糙度、金属度排列的 ORM 贴图。

1. 在着色器编辑器保留 **原理化 BSDF → 材质输出 · 表面**。按 **Shift+A** 搜索 **图像纹理**，用 **Shift+D** 复制两次，分别载入三张图。
2. 把 **纹理坐标 · UV** 分接到三个矢量输入。反照率保留 **sRGB**，连接 **颜色 → 基础色**。
3. ORM 设为 **非色彩**，接入 **分离颜色**，模式选 **RGB**。**绿 → 糙度**，**蓝 → 金属度**，红通道留作 AO 导出。

![通道拆分 · 导出 · BSDF · 糙度 · BSDF · 金属度](./assets/setup-net.svg)

4. 法线图设为 **非色彩**，颜色接到`法线贴图 → 颜色`，空间选切线，UV 贴图与烘焙时保持一致。
5. 连接 **法向 → 原理化 BSDF · 法向**，**强度** 从 **1** 开始。DirectX 图若凹凸颠倒，在重新合并 RGB 前只将绿色改为 **1 − G**。
6. 若供应的是光泽度图，在糙度前加 **运算 → 相减**，第一项填 **1**，第二项接光泽度。

![颜色与数据路径 · 基础色 · 法线贴图 · 糙度](./assets/result-net.svg)
