---
name: unreal-engine-data-layers
title: "编辑器与运行时数据层状态"
description: "分别控制成员归属、编辑器可见性和运行时激活状态。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["世界", "Data Layers Outliner", "Runtime", "Activated"]
sources:
  - title: "Epic Games · 虚幻引擎中的世界分区 - 数据层"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/world-partition-data-layers-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的世界分区"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/world-partition-in-unreal-engine?application_version=5.6"
---

# 编辑器与运行时数据层状态

**内容浏览器 → 添加 → 杂项 → 数据层**

分别控制成员归属、编辑器可见性和运行时激活状态。

- 打开资产，设置**数据层类型**。编辑器层用于组织创作，运行时层还支持在游戏中更改状态。

- 将资产拖入**窗口 → 世界分区 → 数据层大纲视图**。生成的实例保存当前世界专用的设置。

- 选择Actor，右键点击层 → **将选定的Actor添加到选定的数据层**。可在Actor细节面板的数据层中查看归属。

![未加载 / 释放 · 已加载 / 隐藏 · 已激活 / 可见](./assets/controls.svg)

- 眼睛图标隐藏已加载内容，编辑器加载复选框控制驻留。运行时实例还要单独设置**初始运行时状态**。

- 蓝图使用 **Set Data Layer Instance Runtime State**。未加载释放内容，已加载预备但隐藏，已激活则允许显示，仍受父层状态和空间流送影响。

- 运行时输入 `wp.Runtime.ToggleDrawDataLayers` 显示数据层状态，可与大纲视图中的编辑器加载标记对照。
