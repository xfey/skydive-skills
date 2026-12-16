---
name: unreal-engine-nanite-fallback
title: "Nanite构建设置与回退几何体"
description: "单独设置回退三角形预算，保留Nanite流送细节。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["资产", "Nanite", "Fallback Triangle Percent", "Preserve Area"]
sources:
  - title: "Epic Games · 虚幻引擎中的Nanite虚拟几何体"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎MacOS开发要求"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/macos-development-requirements-for-unreal-engine?application_version=5.6"
---

# Nanite构建设置与回退几何体

**内容浏览器 → 右键点击静态网格体 → Nanite → 启用**

单独设置回退三角形预算，保留Nanite流送细节。

- 单个资产可在静态网格体编辑器的**细节 → Nanite设置 → 启用Nanite支持**中开启，应用更改以重建并保存。Epic将macOS的Nanite和VSM列为测试版支持，需要M2或更新的Apple芯片。

- **保持三角形百分比**与**优化相对误差**控制存储的Nanite数据。保留全部三角形、修剪误差为零可保留源细节。

- 将**回退目标**设为三角形百分比，再调整**回退三角形百分比（Fallback Triangle Percent）**。25%表示回退网格目标约为源三角形的四分之一。

![Nanite / 流送细节 · 回退 / 减面 · 保留区域 / 扩边](./assets/controls.svg)

- **回退相对误差**按误差减面。用**显示 → Nanite回退**检查轮廓损失，这可能影响复杂碰撞或默认光追代理。

- 叶片分离、远处变稀的植被可开启**保留区域（Preserve Area）**。它会扩张开放边界，可能扭曲硬表面边缘。
