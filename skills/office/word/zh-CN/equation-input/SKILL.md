---
name: word-equation-input
title: "UnicodeMath 与 LaTeX 公式转换"
description: "切换线性输入方式，组合分式与矩阵，把 Word 公式转换为可编辑的二维排版。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["公式", "UnicodeMath", "LaTeX", "专业型"]
sources:
  - title: "Word 中使用 UnicodeMath 和 LaTeX 的线性格式公式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/linear-format-equations-using-unicodemath-and-latex-in-word"
  - title: "Word 中的键盘快捷方式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/word/keyboard-shortcuts-in-word"
---

# UnicodeMath 与 LaTeX 公式转换

**公式**选项卡在公式区域内解析线性数学表达式。分组语法取决于所选输入格式。

1. 选`插入 > 公式`，或在 Mac 按 `⌃=`（Windows `Alt+=`）。点入公式区域，在**转换**组选择 **Unicode** 或 **LaTeX**。

2. UnicodeMath 输入 `a/(b+c)` 后按空格，圆括号把分母组合起来。矩阵用 `\matrix(a&b@c&d)`，以 `&` 分列、`@` 分行。

![两种输入方式生成同一分式](./assets/equation-input.svg)

3. LaTeX 模式输入 `\frac{a}{b+c}`，无需美元符号。Word 只支持部分 LaTeX 语法。Mac 若没有选择器，可用 UnicodeMath 或**分数**库。

4. 选`转换 > 专业型`生成上下分式。**线性**可重新编辑输入串。只改一处时将转换范围限定在当前公式。
