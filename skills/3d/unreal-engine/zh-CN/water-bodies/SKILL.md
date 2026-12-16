---
name: unreal-engine-water-bodies
title: "水体样条与地形切割"
description: "分别控制岸线形状、河流深度与水面覆盖范围。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["地形", "Water Body", "Water Zone", "Affects Landscape"]
sources:
  - title: "Epic Games · 虚幻引擎中的水体Actor"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/water-body-actors-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎地形编辑层"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/landscape-edit-layers-in-unreal-engine?application_version=5.6"
---

# 水体样条与地形切割

**编辑 → 插件 → Water → 重启 → 放置Actor → 搜索 Water Body**

分别控制岸线形状、河流深度与水面覆盖范围。

- 放置湖泊水体形成闭合轮廓，河流水体沿路径变化，海洋水体包围陆地。水域（Water Zone）管理水面生成范围。

- 移动样条控制点，拖动切线手柄调整曲率。需更急的转弯时从线段右键菜单添加点。

- 在河流点调整**河宽**、**深度**和**速度**。速度值影响沿样条的流向和流速。

![样条 / 岸线 · 深度 / 切割 · 水域 / 覆盖](./assets/controls.svg)

- 开启地形编辑层与**影响地形**进行切割。调整水体高度图混合与衰减，塑造河岸。

- 若样条超出可见水面，查看**水域 → 区域范围**。水体材质负责水面着色，水下后期处理控制浸没视角。
