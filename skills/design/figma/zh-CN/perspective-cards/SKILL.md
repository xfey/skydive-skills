---
name: figma-perspective-cards
title: "三维变换、深度与父画框透视"
description: "在共用三维空间旋转可编辑图层，独立设置透视距离与图层深度。"
app: figma
app_name: "Figma"
app_version: "2026+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [三维变换, 透视, 深度, 背面]
sources:
  - title: "Use 3D transform and perspective effects in Figma Design."
    url: "https://help.figma.com/hc/en-us/articles/44568893374999-Use-3D-transform-and-perspective-effects-in-Figma-Design"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 三维变换、深度与父画框透视

**3D transform** 设置图层在空间中的位置，**Perspective** 设置父框的观察距离。编辑需 Full 席位。

- 若多个图层需共用父画框，先选中它们，用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Frame selection** 包成画框。选子层，在 **Effects → +** 选 **3D transform**。拖动轴手柄或输入角度。X 轴控制俯仰，Y 轴控制左右偏转，Z 轴在画布平面内旋转。

- 修改原点可改变旋转支点。**Backface** 决定翻到背面时是否显示镜像正面。

- 父框选 **Keep nested layers 3D**，再加 **Effects → + → Perspective**。透视距离越短，近大远小越明显。

![两张反向旋转的界面共用父画框视点](./assets/perspective-cards.svg)

- 子层用 **Depth** 沿 Z 轴移动。变化不明显时检查上级是否启用 **Turn into flat plane**，并给父级添加透视或旋转。

- 在 **Dev Mode**（**Shift+D**）中查看对应的 **translateZ**、**transform-style** 与 **perspective** CSS 值。
