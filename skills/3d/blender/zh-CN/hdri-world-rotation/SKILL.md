---
name: blender-hdri-world-rotation
title: "世界环境 HDRI 映射、Z 轴旋转与背景强度"
description: "用映射节点旋转全景环境光，分别控制反射方位与光照强度。"
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["HDRI", "世界环境", "环境纹理", "映射", "反射"]
sources:
  - title: "Blender 4.5 · 世界环境"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/lights/world.html"
  - title: "Blender 4.5 · 环境纹理节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/textures/environment.html"
  - title: "Blender 4.5 · 映射节点"
    url: "https://docs.blender.org/manual/zh-hans/4.5/render/shader_nodes/vector/mapping.html"
---

# 世界环境 HDRI 映射、Z 轴旋转与背景强度

旋转采样矢量改变照明方向，背景强度等比调整整个全景的辐射亮度。

- 着色器编辑器从 **物体** 切换到 **世界环境**，没有世界时新建。保留 **背景 → 世界输出 · 表面**。

- 按 **Shift+A** 添加 **环境纹理**，打开经纬展开的 HDR 或 EXR，选择 **等距圆柱(ERP)**，把颜色接入 **背景 · 颜色**。

- 连接 **纹理坐标 · 生成 → 映射 · 矢量 → 环境纹理 · 矢量**。映射类型设为 **点**，各轴缩放都为 **1**。

![世界节点连接 · 矢量 · 背景 · 世界 · 表面](./assets/setup-net.svg)

- 在渲染视图使用场景世界。若用材质预览，在着色方式下拉框打开 **场景世界**，避免预览自带的环境覆盖设置。

- 把 **映射 → 旋转 Z** 依次设为 **0°、45°、90°**。旋转的是坐标，亮点会反向移动。X 和 Y 保持零，地平线就不会倾斜。

- 将 **背景 → 强度** 从 **1** 改为 **0.5**，环境光减半。要做扫光动画，在首尾帧分别设置 Z 值并悬停按 **I**。

![反射方位 · Z = 0° · Z = 90°](./assets/result-hdri.svg)
