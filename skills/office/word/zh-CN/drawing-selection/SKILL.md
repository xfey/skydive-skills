---
name: word-drawing-selection
title: "绘图画布、连接符与选择窗格层次"
description: "将连接符端点吸附到形状，选取被遮挡的对象，分别控制堆叠顺序与组合。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["绘图画布", "连接符", "选择窗格", "组合"]
sources:
  - title: "向文档添加绘图 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/add-a-drawing-to-a-document"
  - title: "在 Word 中选择形状或其他对象 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/select-a-shape-or-other-object-in-word"
  - title: "在 Word 中换行文本和移动图片 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/wrap-text-and-move-pictures-in-word"
---

# 绘图画布、连接符与选择窗格层次

**绘图画布**容纳相关形状与连接符。**选择窗格**可以选中被其他对象挡住的图形。

1. Windows 选`插入 > 形状 > 新建绘图画布`，在画布内绘图。Mac 若无此命令，可组合浮动形状，普通线条可能需手动调整。

2. 在**形状 > 线条**中选肘形或直线**连接符**，从一个形状的连接点拖到另一个形状的连接点。移动形状时已吸附的端点会跟随。

![连接、层次与显隐](./assets/drawing-selection.svg)

3. 打开`形状格式 > 选择窗格`（Windows `Alt+F10`）。点条目选中被遮挡的形状，双击改名，点眼睛按钮切换显隐。

4. 用**上移一层**或**下移一层**调整叠放位置。按 Shift 多选浮动对象后点**组合**即可整体变换。嵌入型图片要先改为浮动环绕方式。
