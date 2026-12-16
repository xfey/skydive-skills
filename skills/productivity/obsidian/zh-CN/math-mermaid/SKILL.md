---
name: obsidian-math-mermaid
title: "MathJax 公式与 Mermaid 图表"
description: "渲染行内与独立公式，设置图表方向，并让 Mermaid 节点链接到笔记。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["MathJax", "LaTeX", "Mermaid", "插入数学块"]
sources:
  - title: "Obsidian 帮助 · 高级格式语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E9%AB%98%E7%BA%A7%E6%A0%BC%E5%BC%8F%E8%AF%AD%E6%B3%95.md"
  - title: "Obsidian 帮助 · 基本格式语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%9F%BA%E6%9C%AC%E6%A0%BC%E5%BC%8F%E8%AF%AD%E6%B3%95.md"
---

# MathJax 公式与 Mermaid 图表

MathJax 解析美元符号之间的 LaTeX 数学语法。Mermaid 读取语言名为 `mermaid` 的围栏代码块。

1. 行内写 `$x_i^2$`。独立公式可按 `⌘P`（`Ctrl+P`）执行**插入数学块**，或在 `\frac{a}{b}` 上下各放一行 `$$`。

2. 执行**插入代码块**，在开头的三个反引号后紧接 `mermaid`。下一行写 `flowchart LR`，再写 `A --> B`，最后以三个反引号结束。

![公式定界符与流程方向](./assets/math-mermaid.svg)

3. 将 `LR` 改为 `TD` 可从上往下排列。用 `A[笔记]` 设置节点文字，再写 `class A internal-link`，即可打开与文字同名的笔记。

4. 在实时阅览中移出光标，或按 `⌘E`（`Ctrl+E`）进入阅读视图查看结果。修改定界符时可切换至源码模式。
