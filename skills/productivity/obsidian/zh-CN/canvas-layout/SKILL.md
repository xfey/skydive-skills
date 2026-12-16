---
name: obsidian-canvas-layout
title: "白板对齐、分布、缩放与 PNG 导出"
description: "调整多张卡片间距，控制吸附，并导出整个白板或当前可见区域。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["白板", "对齐", "聚焦当前卡片", "导出图片"]
sources:
  - title: "Obsidian 帮助 · 白板"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E7%99%BD%E6%9D%BF.md"
  - title: "Obsidian 帮助 · 快捷键"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E7%94%A8%E6%88%B7%E7%95%8C%E9%9D%A2/%E5%BF%AB%E6%8D%B7%E9%94%AE.md"
---

# 白板对齐、分布、缩放与 PNG 导出

对齐让卡片共用一条基准线，分布让卡片之间的空隙相等。

1. 启用`设置 > 核心插件 > 白板`。在白板框选，或按 Shift 点击调整选区。按 Shift 拖动可沿单轴移动，按 `⌥`（`Alt`）拖动可复制选区。

2. 在选区工具中打开**对齐**。用**顶端对齐**统一上边缘。三张以上卡片可用**横向分布**或**纵向分布**。

![选中卡片的三种排布方式](./assets/canvas-layout.svg)

3. 用**按网格排列**排成网格。在`设置 > 白板`切换**对齐网格**或**对齐物体**，分别吸附到固定间隔或附近物体。

4. 按空格拖动平移。`Shift+2` 对应**聚焦当前卡片**，`Shift+1` 对应**总览全局**。在**导出图片**中选**整个白板**或**仅当前部分**，提高**缩放**可增加像素数。
