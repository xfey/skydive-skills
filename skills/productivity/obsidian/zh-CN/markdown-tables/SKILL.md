---
name: obsidian-markdown-tables
title: "可视化表格编辑与 Markdown 对齐"
description: "移动行、按列排序，在单元格中保留链接别名和图片尺寸的竖线。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["插入表格", "行", "列", "居中对齐"]
sources:
  - title: "Obsidian 帮助 · 高级格式语法"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E9%AB%98%E7%BA%A7%E6%A0%BC%E5%BC%8F%E8%AF%AD%E6%B3%95.md"
  - title: "Obsidian 帮助 · 编辑与预览笔记"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%BC%96%E8%BE%91%E4%B8%8E%E6%A0%BC%E5%BC%8F%E5%8C%96/%E7%BC%96%E8%BE%91%E4%B8%8E%E9%A2%84%E8%A7%88%E7%AC%94%E8%AE%B0.md"
---

# 可视化表格编辑与 Markdown 对齐

实时阅览提供行列控件，笔记仍以 Markdown 表格保存。

1. 按 `⌘P`（`Ctrl+P`）执行**插入表格**。用 `Tab` 和 `Shift+Tab` 在单元格间移动，在末格按 Tab 可新增行。

2. 悬停在左边缘或上边缘拖动行列手柄。右键单击单元格，选**在下方新增行**、**在右侧新增列**，或用**按列升序 (A-Z)**按该列重排数据行。

![分隔行中的列对齐标记](./assets/markdown-tables.svg)

3. 在右键菜单选**左对齐**、**居中对齐**或**右对齐**。源码模式中在表头下方分隔线的对应端添加冒号。

4. 单元格内的竖线写成 `\|`。用 `[[笔记\|显示名]]` 或 `![[image.png\|240]]` 避免链接或嵌入内容被拆列。
