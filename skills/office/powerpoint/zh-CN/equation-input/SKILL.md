---
name: powerpoint-equation-input
title: "公式结构、线性输入与 LaTeX 转换"
description: "用结构占位框编辑公式，将受支持的线性语法转换为上下排列的数学排版。"
app: powerpoint
app_name: "Microsoft PowerPoint"
app_version: "Microsoft 365"
category: office
lang: zh-CN
os: [macos, windows]
tags: [公式, LaTeX, UnicodeMath, 专业型, 分数]
sources:
  - title: "编写方程式或公式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/training/write-an-equation-or-formula"
  - title: "Word 中使用 UnicodeMath 和 LaTeX 的线性格式公式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/linear-format-equations-using-unicodemath-and-latex-in-word"
  - title: "使用键盘快捷方式创建 PowerPoint 演示文稿 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/powerpoint/use-keyboard-shortcuts-to-create-powerpoint-presentations"
---

# 公式结构、线性输入与 LaTeX 转换

选择`插入 > 公式 > 插入新公式`（Windows 按 Alt+=）。单击数学区域显示**公式**工具。普通文本框会把命令当作文字。

1. 在**结构**中插入**分数**或**上下标**。单击各虚线框输入内容，输入下一个运算符前可用方向键退出嵌套指数。

2. UnicodeMath 线性输入中键入 `(a+b)/c`，自动转换开启时按空格生成分式。`x^2` 表示上标，`x_i` 表示下标。

![线性 (UnicodeMath)，分数 (占位框)，专业型 (上下排列)](./assets/equation-input.svg)

3. 已有 LaTeX 源码时，在 Microsoft 365 Word 的公式区域选`公式 > 转换 > LaTeX`，输入不含美元符号的 `\frac{a+b}{c}`，再选**转换 > 专业型**。

4. 复制排版后的公式，在 PowerPoint 按 ⌘V（Windows 为 Ctrl+V）粘贴，保留 Office 公式格式以便编辑。PowerPoint 官方文档列出的线性输入格式为 UnicodeMath，也可直接用**分数**结构重建。
