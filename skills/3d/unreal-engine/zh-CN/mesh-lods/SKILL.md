---
name: unreal-engine-mesh-lods
title: "静态网格体LOD减面与切换阈值"
description: "根据屏幕投影尺寸控制每一级保留的几何量。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "LOD Group", "Screen Size", "Percent Triangles"]
sources:
  - title: "Epic Games · 为虚幻引擎静态网格体自动生成LOD"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/static-mesh-automatic-lod-generation-in-unreal-engine?application_version=5.6"
---

# 静态网格体LOD减面与切换阈值

**静态网格体编辑器 → 细节 → LOD设置**

根据屏幕投影尺寸控制每一级保留的几何量。

- 手调前先选 **LOD组** 预设。切换组可能覆盖已有减面设置。

- **LOD数量**包含LOD 0，修改后点击应用更改。三级对应索引0、1、2。

- 展开 **LOD 1 → 简化设置**，按基础LOD设置三角形百分比。在视口LOD菜单检查轮廓与UV接缝。

![LOD 0 / 源模型 · LOD 1 / 减面 · 屏幕尺寸 / 切换](./assets/controls.svg)

- 取消**自动计算LOD距离**以编辑屏幕尺寸。阈值越低，物体远离时切换到粗网格的时机越晚。

- 预览切回**自动**，推拉视角检查过渡。Nanite连续选择簇，离散LOD应在传统渲染路径下评估。
