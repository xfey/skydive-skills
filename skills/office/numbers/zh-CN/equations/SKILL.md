---
name: numbers-equations
title: "LaTeX 与 MathML 方程对象"
description: "将排版后的数学方程嵌入文本或自由放在工作表上，再次打开源码编辑。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["方程", "LaTeX", "MathML", "内联"]
sources:
  - title: "在 Mac 上的 Numbers 表格中添加数学方程 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tanc4ea80a51/mac"
  - title: "Mac 上 Numbers 表格的键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tana45192591/mac"
  - title: "在 Mac 上的 Numbers 表格中使用表格单元格中的数据计算值 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/calculate-values-using-data-in-table-cells-tan727173a8/15.4/mac/1.0"
---

# LaTeX 与 MathML 方程对象

将排版后的数学方程嵌入文本或自由放在工作表上，再次打开源码编辑。

1. 选取`插入 > 方程`（⌥⌘E）。若要内联放置，先在文本框或形状内点按。若要浮动放置，先取消选择再调用命令。

2. 输入 LaTeX 表达式，如 `\frac{x^2}{2}`，或 MathML，如 `<math><msup><mi>x</mi><mn>2</mn></msup></math>`。在源码下方查看预览。

3. 点按**插入**。拖移浮动方程可定位，剪切并粘贴到文本框内可让它随周围文字排布。

![源码 → LaTeX → MathML · 插入 → ⌥⌘E → 预览 · 放置 → 内联 → 浮动](./assets/diagram.svg)

4. 连按方程，修改源码并点按**更新**。在边栏调整大小或颜色，也可拖移白色控制柄调整对象大小。

5. 方程用于显示数学记号。若要取得计算值，选择表格单元格，键入 `=` 打开公式编辑器，例如输入 `=A2^2/2`。
