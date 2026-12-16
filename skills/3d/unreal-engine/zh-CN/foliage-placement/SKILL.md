---
name: unreal-engine-foliage-placement
title: "植被密度、放置筛选与距离淡出"
description: "按表面分布实例化网格体并控制显示距离。"
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["地形", "Foliage Mode", "Align to Normal", "Cull Distance"]
sources:
  - title: "Epic Games · 虚幻引擎中的植被模式"
    url: "https://dev.epicgames.com/documentation/zh-cn/unreal-engine/foliage-mode-in-unreal-engine?application_version=5.6"
---

# 植被密度、放置筛选与距离淡出

**模式 → 植被 → 绘制 · ⇧3（Shift+3）**

按表面分布实例化网格体并控制显示距离。

- 拖入静态网格体并勾选活动类型。静态网格体植被批量绘制实例，Actor植被放置独立Actor，成本更高。

- 笔刷**点密度**乘以各类型的密度。半径限制间距。按住Shift绘制可擦除至**擦除密度**。

- 启用地形或静态网格体表面筛选。**地面坡度角**用度数，**高度**用世界坐标Z。水平面坡度为0°。

![密度 / 间距 · 坡度 / 朝向 · 距离 / 淡出](./assets/controls.svg)

- 选择统一或自由缩放，设置上下限。**对齐法线**使实例随表面倾斜。用**重新应用**勾选要更新的属性，修改已有笔触。

- 传统网格体设置**剔除距离**起止值。材质遮罩乘以 **PerInstanceFadeAmount** 从1淡至0。Nanite植被忽略这组剔除和淡出设置。
