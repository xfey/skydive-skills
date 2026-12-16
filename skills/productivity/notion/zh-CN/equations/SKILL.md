---
name: notion-equations
title: "KaTeX 行内公式与独立公式区块"
description: "短公式随段落排版，独立公式区块可单独移动和编辑。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["KaTeX", "行内公式", "公式区块"]
sources:
  - title: "数学公式"
    url: "https://www.notion.com/zh-cn/help/math-equations"
---

# KaTeX 行内公式与独立公式区块

短公式随段落排版，独立公式区块可单独移动和编辑。

1. 在段落里输入 `$$x^2$$`，补齐末尾两个美元符号后就地渲染。

2. 选中已有表达式，点击 `√x` 或按 `⌘⇧E`（`Ctrl+Shift+E`）。在行内输入框按回车完成。

3. 输入 `/math` 后回车插入独立区块。点击区块内部，或选中后按 `⌘Enter`（`Ctrl+Enter`）编辑。

![$$x^2$$ — 行内公式 · /math — 独立区块 · \frac{a}{b} — 参数分组](./assets/diagram.svg)

4. 多字符上下标用花括号分组，如 `x_{ij}^{12}`。在编辑器内直接输入 `\frac{a}{b}`，无需美元符号。

5. 点击渲染后的行内公式可重开源码。多行对齐可在表达式内使用 `aligned`。KaTeX 只支持部分 LaTeX 语法。
