---
name: illustrator-pattern-brush
title: "图案画笔：图块分工、转角生成与适配方式"
description: "图案画笔沿路径重复边线图块，并为转角和开放端点分别指定图块。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [图案画笔, 转角图块, 边线图块, 间距]
sources:
  - title: "创建画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-brushes.html"
  - title: "画笔面板概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/brushes-panel-overview.html"
  - title: "修改画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/modify-brushes.html"
---

# 图案画笔：图块分工、转角生成与适配方式

每段路径需要容纳整数个重复单元。适配选项决定如何分配剩余长度。

1. **创建边线图块**　让图稿在图块两端对齐。选中图稿，按 **F5** 打开 `窗口 > 画笔`，点**新建画笔 > 图案画笔**。先设**间距 0%** 检查接缝。
2. **分配图块**　边线图块沿各段重复。外角和内角图块分别处理凸角与凹角。起点和终点图块只出现在开放路径上。

![边线图块对齐 · 边线图块两端等高 · 间距为 0% 时连续相接](./assets/setup.svg)

3. **生成转角**　打开转角图块菜单，试用**自动居中**。需要特定接缝时，可把自定义转角图稿存为图案色板，再从图块菜单选择。
4. **适配重复单元**　**伸展以适合**改变图块长度以接合转角。**添加间距以适合**保留比例，但会分开图块。**近似路径**微调画笔走向以容纳完整图块。
5. **调整范围**　将画笔应用到所选路径。用**所选对象的选项**局部缩放。双击画笔修改定义。`对象 > 扩展外观` 可将重复单元转成路径。

![转角图块与间距 · 外角与内角分别处理 · 增加间距后接缝断开](./assets/result.svg)
