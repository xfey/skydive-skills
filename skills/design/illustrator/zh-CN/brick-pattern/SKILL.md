---
name: illustrator-brick-pattern
title: "图案选项：砖块偏移、重叠顺序与独立缩放"
description: "图案选项定义重复周期和重叠顺序，缩放命令可单独改变图案填充的尺寸。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [图案选项, 砖形（按行）, 无缝图案, 色板]
sources:
  - title: "创建和应用图案"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-patterns/create-patterns.html"
  - title: "编辑图案"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-patterns/edit-patterns.html"
  - title: "缩放对象"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/manage-objects/reshape-transform-objects/scale-objects.html"
---

# 图案选项：砖块偏移、重叠顺序与独立缩放

图块宽高决定重复周期。图稿可以超出图块边界，与相邻副本交叠。

1. **设置边界**　选中原稿，执行 `对象 > 图案 > 制作`。在**图案选项**中取消**使图块大小适合插图**，即可独立输入**宽度**和**高度**。
2. **选择图块类型**　选择 **砖形（按行）** 时，每行横移量为宽度 × **砖块偏移**。图块为 120 × 80 px、偏移为 1/2 时横移 60 px。选择 **砖形（按列）** 时，按高度计算，纵移 40 px。

![砖形（按行），偏移 1/2 · 图块边界 120 × 80 px · 相邻两行错开 60 px](./assets/setup.svg)

3. **处理重叠**　将图稿移过图块边界。用**重叠**指定哪一侧的副本在前。**副本数量**只改变预览范围。
4. **编辑色板**　点**完成**，将图案色板应用到填充。双击色板可联动修改所有应用位置。选**保存副本**可另存变体。
5. **缩放填充**　双击**缩放工具**（**S**）或执行 `对象 > 变换 > 缩放`。取消**变换对象**，勾选**变换图案**。缩放至 70% 后周期为 **84 × 56 px**，外轮廓不变。

![仅变换图案 · 原尺寸 120 × 80 px · 缩到 70% 后为 84 × 56 px](./assets/result.svg)
