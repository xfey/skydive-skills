---
name: illustrator-pattern-brush
title: "用图案画笔制作能转角的装饰边框"
description: "分别定义边线和转角图形，让装饰单元沿画框完整重复。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [图案画笔, 边线图块, 外角, 装饰边框]
sources:
  - title: "创建画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/create-brushes.html"
  - title: "画笔面板概述"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/brushes-panel-overview.html"
  - title: "修改画笔"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/apply-and-edit-strokes/modify-brushes.html"
---

# 用图案画笔制作能转角的装饰边框

菱形花边的直段要首尾相接，直角处则需要单独的转角图形。

1. 在水平细条中央放菱形，让细条两端等高并恰好落在图块左右边界。原稿中若用过画笔描边，先扩展其外观。
2. 选中单元，在 `窗口 > 画笔` 点**新建画笔 > 图案画笔**。检查边线图块预览，**间距**先设为 **0%**。

![从单元到连续花边，边线图块两端等高，细条在接缝处相连](./assets/setup.svg)

3. 打开外角图块菜单，试用**自动居中**。框内有凹角时也要设置内角图块。用带缺口的画框预览效果。
4. 对比**伸展以适合**与**添加间距以适合**。前者能让细条接上，后者保留菱形比例，但细条之间可能出现断口。
5. 先以 **1 pt** 描边测试。只改某一圈花边时，选中该路径，在**画笔**面板点**所选对象的选项**调整缩放。

![让图案顺着边框转角，外角与内角分别处理，增加间距会让细条断开](./assets/result.svg)
