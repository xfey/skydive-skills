---
name: unreal-engine-project-maps
title: "启动地图、游戏模式默认值与关卡覆盖"
description: "定位编辑器启动、编辑器内运行与打包启动之间的差异。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["交付", "Maps & Modes", "Game Default Map", "GameMode Override"]
sources:
  - title: "Epic Games · 虚幻引擎项目设置的项目分段"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/project-section-of-the-unreal-engine-project-settings?application_version=5.6"
  - title: "Epic Games · 虚幻引擎项目设置的渲染设置"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/rendering-settings-in-the-unreal-engine-project-settings?application_version=5.6"
---

# 启动地图、游戏模式默认值与关卡覆盖

**编辑 → 项目设置 → 项目 → 地图和模式**

定位编辑器启动、编辑器内运行与打包启动之间的差异。

- **编辑器启动地图**用于正常启动编辑器。**游戏默认地图**用于运行游戏时未明确指定地图的情形。

- 设置**默认游戏模式**，展开所选游戏模式查看默认Pawn类、玩家控制器类与HUD类。

- 打开**窗口 → 世界设置 → 游戏模式 → 游戏模式覆盖**单独设定关卡。无表示继承项目设置。修改覆盖后保存关卡。

![启动 / 地图 · 游戏模式 / 覆盖 · PIE / 生成点](./assets/controls.svg)

- 运行下拉菜单可选**默认玩家起点**或**当前摄像机位置**。PIE通常运行当前加载的关卡，即使游戏默认地图不同。

- 限定烘焙地图集合时，在**项目 → 打包**将必要地图加入列表。通过名称动态打开的地图需单独检查。
