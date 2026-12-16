---
name: notion-mermaid-diagrams
title: "代码区块中的 Mermaid 图表"
description: "代码区块的语言设置决定 Mermaid 源码能否渲染为图表。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["Mermaid", "代码区块", "流程图"]
sources:
  - title: "代码区块"
    url: "https://www.notion.com/zh-cn/help/code-blocks"
  - title: "Notion 更新日志 · 2021-12-23 · Mermaid 代码区块"
    url: "https://www.notion.com/zh-cn/releases/2021-12-23"
  - title: "Notion 更新日志 · 2022-08-11 · 进度条、默认模板与 /mermaid"
    url: "https://www.notion.com/zh-cn/releases/2022-08-11"
---

# 代码区块中的 Mermaid 图表

代码区块的语言设置决定 Mermaid 源码能否渲染为图表。

1. 输入 `/mermaid`，或用 `/代码` 插入区块，在左上角语言菜单选 `Mermaid`。直接输入图表源码，省去 Markdown 代码围栏。

2. 首行用 `flowchart LR` 从左到右排布，或用 `flowchart TD` 从上往下。下一行写 `A[输入] --> B{判断}`。

3. 另起一行写 `B -->|是| C[输出]`。在 `B -->|否| A` 中复用 `B`，让第二条边回到起点。

![Mermaid — flowchart LR · A --> B — 有向连线 · B --> C & D — 两个分支](./assets/diagram.svg)

4. 在左上角第二个下拉菜单选择分屏，同时查看源码与渲染结果。切换到预览可只显示图表。

5. `自动换行` 只影响源码显示。语句之间需要实际换行或 Mermaid 分隔符。点击 `拷贝` 可复制源码。
