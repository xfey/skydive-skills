---
name: illustrator-brick-pattern
title: "用半砖错位图案制作无缝包装纸"
description: "固定图块周期，控制交叠顺序，单独缩放包装上的图案。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [图案选项, 砖形, 无缝图案, 色板]
sources:
  - title: "创建和应用图案"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-patterns/create-patterns.html"
  - title: "编辑图案"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-patterns/edit-patterns.html"
  - title: "缩放对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/scale-objects.html"
---

# 用半砖错位图案制作无缝包装纸

把相邻两行叶片错开半个图块，打破上下对齐的直列。

1. 选一枝叶片，执行 `对象 > 图案 > 制作`。在**图案选项**中取消**使图块大小适合插图**，让叶片大小与重复间距各自独立。
2. 设**图块类型 > 砖形（按行）**、**砖块偏移 1/2**、**宽度 120 px**、**高度 80 px**。下一行横向错开 **60 px**。

![固定 120 × 80 px 的重复周期，图块边界和叶片，相邻两行错开 60 px](./assets/setup.svg)

3. 预览 **5 × 5** 个副本。把叶尖移过图块边界，调**重叠**决定哪片叶子在前。另一侧会自动出现对应副本。
4. 点**完成**，把图案色板应用到包装轮廓。双击色板可联动修改所有填充，另做配色时选**保存副本**。
5. 选 `对象 > 变换 > 缩放`。取消**变换对象**，勾选**变换图案**，等比缩到 **70%**，周期变为 **84 × 56 px**。

![单独缩放包装上的图案，原尺寸 120 × 80 px，缩到 70% 后为 84 × 56 px](./assets/result.svg)
