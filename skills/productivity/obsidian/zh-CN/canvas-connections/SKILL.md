---
name: obsidian-canvas-connections
title: "白板连线、文字与箭头方向"
description: "连接卡片边缘，改接端点，设定箭头并标记白板中的关系。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["白板", "直线方向", "编辑文字", "跟随连接"]
sources:
  - title: "Obsidian 帮助 · 白板"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E7%99%BD%E6%9D%BF.md"
  - title: "Obsidian 帮助 · 插件"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%8F%92%E4%BB%B6.md"
---

# 白板连线、文字与箭头方向

白板连线包含两个端点，可附加文字。方向独立于卡片位置。

1. 启用`设置 > 核心插件 > 白板`。打开 `.canvas` 文件，指向卡片边缘，将实心圆拖到另一张卡片边缘。

2. 选中连线，打开**直线方向**。默认箭头指向第二张卡片，可选**无方向**、**单向**或**双向**。

![同一对卡片的三种箭头设置](./assets/canvas-connections.svg)

3. 双击连线输入文字，按 `Esc` 或单击外部完成。**设置颜色**可更改选中连线的颜色。

4. 指向连线可显示端点手柄。拖至其他卡片可改接，在空白处松开则断开连接。
