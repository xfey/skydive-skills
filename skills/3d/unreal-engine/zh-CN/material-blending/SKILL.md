---
name: unreal-engine-material-blending
title: "表面混合模式与着色模型"
description: "在材质设置中分别选择像素覆盖方式与光照响应。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "Blend Mode", "Opacity Mask", "Shading Model"]
sources:
  - title: "Epic Games · 虚幻引擎中的材质混合模式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/material-blend-modes-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的着色模型"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/shading-models-in-unreal-engine?application_version=5.6"
---

# 表面混合模式与着色模型

**材质编辑器 → 选中主节点 → 细节 → 材质**

在材质设置中分别选择像素覆盖方式与光照响应。

- 将**材质域**设为**表面**。混合模式与着色模型决定结果节点启用哪些输入。

- **不透明**覆盖像素。**遮罩**将不透明度遮罩与**不透明度遮罩剪切值**比较，丢弃低于阈值的像素。

- **半透明**支持连续不透明度。检查半透明光照模式与重叠表面，留意排序和过度绘制。

![不透明 / 全覆盖 · 遮罩 / 裁切 · 半透明 / 部分覆盖](./assets/controls.svg)

- **默认光照**开放物理输入，**无光照**使用自发光呈现颜色，**透明涂层**增加粗糙度独立的高光层。

- 启用**双面**绘制背面。**双面植被**还能通过次表面颜色控制薄片几何体的透光响应。
