---
name: unreal-engine-light-mobility
title: "光源移动性与烘焙贡献"
description: "确定运行时可变的光源属性及需要重新构建的光照。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["光照", "Mobility", "Static", "Stationary", "Movable"]
sources:
  - title: "Epic Games · 虚幻引擎中的光源类型及其移动性"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · 虚幻引擎中的虚拟阴影贴图"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.6"
---

# 光源移动性与烘焙贡献

**选择光源 → 细节 → 变换 → 移动性**

确定运行时可变的光源属性及需要重新构建的光照。

- **静态**固定变换、颜色和强度。启用静态光照时，修改烘焙光照后选**构建 → 仅构建光照**。

- **固定（Stationary）**锁定变换，运行时可改颜色与强度。烘焙的间接光保留构建时的贡献。

- 用**优化视图模式 → 固定光源重叠**查找阴影通道耗尽区域。重叠固定光源最多可用四个预计算阴影通道，实际可能更少。

![静态 / 烘焙 · 固定 / 可调强度 · 可移动 / 变换](./assets/controls.svg)

- **可移动**允许改变变换。通过限制局部光源衰减半径及投影物数量控制动态阴影成本。

- Lumen全局光照会隐藏预计算光照贴图。全动态Lumen场景使用固定或可移动光源提供直接照明。
