---
name: obsidian-multiple-cursors
title: "多光标、矩形选择与行交换"
description: "同时编辑离散位置或纵向文本区域，为整行移动分配快捷键。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["在上方添加光标", "在下方添加光标", "与上一行互换"]
sources:
  - title: "Obsidian 帮助 · 多光标模式"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E5%A4%9A%E5%85%89%E6%A0%87%E6%A8%A1%E5%BC%8F.md"
  - title: "Obsidian 帮助 · 编辑相关的快捷键"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E7%BC%96%E8%BE%91%E7%9B%B8%E5%85%B3%E7%9A%84%E5%BF%AB%E6%8D%B7%E9%94%AE.md"
  - title: "Obsidian 帮助 · 快捷键"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E5%BF%AB%E6%8D%B7%E9%94%AE.md"
---

# 多光标、矩形选择与行交换

每个光标接收相同输入。若某处有选区，输入会替换该处的文字。

1. 在编辑视图中按住 `⌥`（`Alt`）点击其他位置。要纵向增加光标，按 `⌘P`（`Ctrl+P`）执行**在上方添加光标**或**在下方添加光标**。

2. 按住 `⇧⌥`（`Shift+Alt`）拖动，在连续多行中框选矩形区域。也可以按住鼠标中键拖动。

![光标位置与行移动](./assets/multiple-cursors.svg)

3. 按 `Esc` 或直接单击恢复单光标。连续选中多行可整段移动。

4. 在`设置 > 快捷键`为**与上一行互换**和**与下一行互换**分配按键，例如空闲的 `⌥↑/↓`（`Alt+↑/↓`）。每次移动一行。
