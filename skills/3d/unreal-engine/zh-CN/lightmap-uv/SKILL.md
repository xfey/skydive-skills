---
name: unreal-engine-lightmap-uv
title: "重新打包静态光照贴图UV"
description: "为烘焙静态光照建立独占且留有间距的UV通道。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Lightmap UVs", "Build Settings", "Lightmap Coordinate Index"]
sources:
  - title: "Epic Games · 在虚幻引擎中生成光照贴图UV"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/generating-lightmap-uvs-in-unreal-engine?application_version=5.6"
---

# 重新打包静态光照贴图UV

**静态网格体编辑器 → 细节 → LOD 0 → 构建设置**

为烘焙静态光照建立独占且留有间距的UV通道。

- 启用**生成光照贴图UV**。将**源光照贴图索引**指向已有的UV岛布局，常用UV 0。

- 选择独立的**目标光照贴图索引**，常用1。生成器重新打包原有UV岛，不会切出新接缝。

- 将**最小光照贴图分辨率**设为预计最低烘焙分辨率，例如64。它决定纹素间距。点击应用更改。

![UV 0 / 原始岛 · UV 1 / 留白打包 · 64 → 128 / 烘焙尺寸](./assets/controls.svg)

- 在**常规设置**中让**光照贴图坐标索引**匹配目标通道。实际光照贴图分辨率应达到或超过打包下限。

- 在工具栏UV预览中选择目标通道。若单个UV岛内部重叠或折叠，先编辑接缝或重新展开再打包。
