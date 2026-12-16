---
name: illustrator-width-profile
title: "用宽度工具制作可复用的书法收笔"
description: "给下行笔画分配不对称宽度，两端收尖，再把粗细节奏套到另一条曲线。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [宽度工具, 书法, 可变宽度, 宽度配置文件]
sources:
  - title: "创建可变宽度笔划"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-variable-width-strokes.html"
  - title: "编辑外观属性"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/special-effects-styles/apply-graphic-styles/edit-appearance-attributes.html"
---

# 用宽度工具制作可复用的书法收笔

中心路径决定笔势，三个宽度点控制起笔、按压和收笔。

1. 用**钢笔工具（P）**画一条开放的 S 形曲线，设 **2 pt** 实线描边。有多重描边时先在 `窗口 > 外观` 点选目标描边行。
2. 按 **Shift+W** 选**宽度工具**，在曲线约三分之一处向外拖。双击菱形点打开**宽度点编辑**。

![分别控制路径两边，放置宽度点，两边分别为 2 pt 和 6 pt](./assets/setup.svg)

3. 解除两侧联动，将**边 1** 设为 **2 pt**、**边 2** 设为 **6 pt**。这里总宽 **8 pt**，中心路径位置不变。
4. 在两端各加一个宽度点，把手柄收至接近零。沿路径移动最宽的点，就能改变重笔位置。
5. 打开**描边**面板的宽度配置文件列表，点**添加到配置文件**并命名。将它套到另一条实线，调描边粗细可整体缩放轮廓。

![保留可调的粗细节奏，移动重笔位置，把配置文件套到另一条曲线](./assets/result.svg)
