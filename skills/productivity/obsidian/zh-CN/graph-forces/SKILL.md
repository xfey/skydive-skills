---
name: obsidian-graph-forces
title: "图谱力度、文本淡出与连线显示"
description: "调节节点间距，辨别连线方向，控制不同缩放级别下的文字显示。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["力度", "文本透明度", "节点间的排斥力", "连线长度"]
sources:
  - title: "Obsidian 帮助 · 关系图谱"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%85%B3%E7%B3%BB%E5%9B%BE%E8%B0%B1.md"
  - title: "Obsidian 帮助 · 书签"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E4%B9%A6%E7%AD%BE.md"
---

# 图谱力度、文本淡出与连线显示

**力度**控制节点位置，**外观**决定网络的绘制方式。

1. 启用`设置 > 核心插件 > 关系图谱`。按 `⌘G`（`Ctrl+G`），点齿轮展开**力度**。

2. 提高**图谱向心力**可收拢外围节点，提高**节点间的排斥力**可拉开密集节点。拖动节点后松手，图谱会重新排布。

![不同力度下的同一组节点](./assets/graph-forces.svg)

3. **相连节点间的吸引力**调节已有连线的拉力，**连线长度**调整理想间距。两者都不会在源文件中创建链接。

4. 在**外观**中分别调整**节点大小**和**连线粗细**。开启**箭头**后放大查看方向，调整**文本透明度**控制名称淡出的时机。
