---
name: illustrator-gradient-mesh
title: "用渐变网格表现珠子的高光和反光"
description: "用网格手柄塑造高光，把背光面的反光带和暗部分开控制。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [渐变网格, 网格点, 明暗, 高光]
sources:
  - title: "创建网格对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-meshes/create-mesh-objects.html"
  - title: "编辑网格对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-meshes/edit-mesh-objects.html"
---

# 用渐变网格表现珠子的高光和反光

从珊瑚色圆形开始。先用稀疏网格确定明暗位置，减少移动高光时产生的波纹。

1. 选圆形，执行 `对象 > 创建渐变网格`。设**行数 4、列数 4**，**外观**选**平铺**，保留底色。
2. 用**网格工具（U）**选中心偏左上的交点。从 `窗口 > 色板` 拖浅桃色到该点。拖到网格面片内部会给更大的区域着色。

![在 4 × 4 网格上安排光源，网格线顺着珠面弯曲，高光点偏离中心](./assets/setup.svg)

3. 把右下方内侧网格点设为酒红色，靠外缘的点换成较亮的红色，形成一线反光。
4. 用**直接选择工具（A）**缩短浅桃色点附近的手柄来收紧高光，保持相邻网格线走向一致。
5. 只在明暗转折偏软的地方用 **U** 补点。按住 **Option**（Windows **Alt**）单击多余的网格点删除。

![控制反光带宽度，内部压暗，边缘提亮，缩短手柄收紧高光](./assets/result.svg)
