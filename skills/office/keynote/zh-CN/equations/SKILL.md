---
name: keynote-equations
title: "行内与浮动的 LaTeX、MathML 方程"
description: "插入可修改源码的数学表达式，切换随文排版与自由定位。"
app: keynote
app_name: "Apple Keynote"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["方程", "公式", "LaTeX", "MathML", "行内"]
sources:
  - title: "在 Mac 上的 Keynote 讲演中添加数学方程 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tan72a69d01f/mac"
  - title: "Mac 上 Keynote 讲演的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/keynote/tanfde4a3e6d/16.0/mac/1.0"
---

# 行内与浮动的 LaTeX、MathML 方程

插入可修改源码的数学表达式，切换随文排版与自由定位。

1. 要插入行内方程，将插入点放入文本框或形状。要自由定位，点按幻灯片外部取消所有选择。

2. 选`插入 > 方程`（⌥⌘E）。在方程栏直接输入 `\frac{a}{b}` 等 LaTeX 命令。

3. 也可输入 MathML，如 `<math><msup><mi>x</mi><mn>2</mn></msup></math>`。点按**插入**排版表达式。

![方程（LaTeX · MathML），行内（跟随文字），浮动（选择控制柄）](./assets/diagram.svg)

4. 连按方程编辑源码，然后点按**更新**。通过**格式**设置大小与颜色，或拖移白色控制柄改变大小。

5. 从中心拖移浮动方程可重新定位。按 ⌘X 剪切，再在文本插入点按 ⌘V 粘贴，即可转为行内方程。
