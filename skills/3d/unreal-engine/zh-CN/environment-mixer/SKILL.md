---
name: unreal-engine-environment-mixer
title: "环境光源混合器与天空捕获"
description: "统一调节定向日光、大气、云层着色与天空环境光更新。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照", "Environment Light Mixer", "Sky Atmosphere", "Real Time Capture"]
sources:
  - title: "Epic Games · 虚幻引擎中的环境光源混合器"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/environment-light-mixer-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的光源类型及其移动性"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.6"
---

# 环境光源混合器与天空捕获

**窗口 → 环境光源混合器 → 创建大气光源0**

统一调节定向日光、大气、云层着色与天空环境光更新。

- 创建**天空大气**与定向光源。启用**大气太阳光**，主光盘用索引0，第二光盘用1。

- 旋转定向光源同时改变高度角与散射。将**属性细节**从最低切换为常规或常规+高级，展开更多控件。

- 添加**天空光照**，选择捕获场景，在支持的固定或可移动天空光照上启用**实时捕获**以更新环境光。

![太阳 / 高度角 · 天空光照 / 捕获 · 云与雾 / 分层](./assets/controls.svg)

- 添加**体积云**并指定体积材质。在大气光源上启用**投射云阴影**。

- 从**放置Actor → 视觉效果**添加指数高度雾。雾密度控制消光，雾高度衰减控制垂直变化。开启体积雾可获得局部光源散射。
