---
name: obsidian-outline-folding
title: "标题折叠、列表层级与大纲移动"
description: "按光标位置或整篇笔记折叠内容，利用大纲移动完整章节。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["折叠标题", "折叠缩进", "大纲"]
sources:
  - title: "Obsidian 帮助 · 折叠"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E6%8A%98%E5%8F%A0.md"
  - title: "Obsidian 帮助 · 大纲"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%A4%A7%E7%BA%B2.md"
---

# 标题折叠、列表层级与大纲移动

小标题统领其下内容，直到遇到同级或更高级标题。缩进项跟随父行。

1. 在`设置 > 编辑器`打开**折叠标题**和**折叠缩进**。指向小标题或列表父项左侧，点击折叠箭头。

2. 在`设置 > 快捷键`给**折叠/展开当前行**分配空闲组合键，例如尚未占用的 `⇧⌘J`（`Ctrl+Shift+J`）。可分别绑定**折叠**和**展开**以逐级调整。

![标题折叠影响的范围](./assets/outline-folding.svg)

3. 按 `⌘P`（`Ctrl+P`）执行**折叠所有标题和列表**或**展开所有标题和列表**。折叠时原文位置不变。

4. 启用`设置 > 核心插件 > 大纲`，执行**显示大纲页面**。点击条目跳转，拖动条目则移动标题及整节正文。
