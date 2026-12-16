---
name: unreal-engine-material-inputs
title: "材质图表输入与PBR通道打包"
description: "将颜色、线性遮罩与法线接入默认光照表面。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["材质", "Material Editor", "Base Color", "ORM", "Normal"]
sources:
  - title: "Epic Games · 材质输入"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/material-inputs-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的纹理资产编辑器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/texture-asset-editor-in-unreal-engine?application_version=5.6"
---

# 材质图表输入与PBR通道打包

**材质编辑器 → 材质图表 → 材质主节点**

将颜色、线性遮罩与法线接入默认光照表面。

- 把纹理资产拖入图表创建采样。颜色RGB接**底色（Base Color）**，避免将高光烘入底色。

- ORM贴图关闭sRGB。R接**环境光遮蔽**，G接**粗糙度**，B接**金属感**。先核对源贴图通道顺序。

- 粗糙度从0到1，高光由锐利变宽。单一表面中非金属的金属感设0，金属设1。

![R / 环境光遮蔽 · G / 粗糙度 · B / 金属感](./assets/controls.svg)

- 常见非金属的**高光度（Specular）**为0.5时，正入射反射率约4%。切线空间**法线**使用Normal类型采样。

- 将RGB乘以标量后接**自发光颜色**可得到大于1的值。点击**应用**更新关卡材质。
