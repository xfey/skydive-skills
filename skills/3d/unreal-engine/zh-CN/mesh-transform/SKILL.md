---
name: unreal-engine-mesh-transform
title: "烘焙枢轴点、转换网格体与合并Actor"
description: "区分网格体空间调整、表示形式转换与绘制几何体合并。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Edit Pivot", "Bake Transform", "Convert", "Merge Actors"]
sources:
  - title: "Epic Games · 虚幻引擎中的建模工具"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/modeling-tools-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 在虚幻引擎中合并Actor"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/merging-actors-in-unreal-engine?application_version=5.6"
---

# 烘焙枢轴点、转换网格体与合并Actor

**建模模式 → XForm → 编辑枢轴点 · ⇧5（Shift+5）**

区分网格体空间调整、表示形式转换与绘制几何体合并。

- 拖动控件或选择包围盒预设。**应用到所有LOD**保持各级对齐。接受后枢轴点烘焙进资产，影响其他实例。

- 用**烘焙变换**把旋转或缩放写入顶点。负缩放后检查法线与Actor剩余变换。

- **转换**改变输出类型。动态网格体保存在关卡中，选静态网格体并指定资产路径可跨关卡复用。

![枢轴 / 网格原点 · 烘焙 / 顶点空间 · 批处理 / 实例](./assets/controls.svg)

- 多选Actor → **Actor → 合并Actor → 合并Actor设置**。合并按材质组合几何体，批处理将相同网格体组织成实例。

- **简化**生成减面代理，**近似**适合复杂源表面。创建资产前查看该方式的输出枢轴点与替换选项。
