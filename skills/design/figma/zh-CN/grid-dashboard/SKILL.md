---
name: figma-grid-dashboard
title: "自动布局网格的轨道、比例与跨格"
description: "混用固定与比例轨道，设置子层跨行、跨列及单元格填充方式。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [自动布局, 网格, 跨列, 跨行, fr]
sources:
  - title: "Use the grid auto layout flow"
    url: "https://help.figma.com/hc/en-us/articles/31289469907863-Use-the-grid-auto-layout-flow"
  - title: "Guide to auto layout in Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma"
---

# 自动布局网格的轨道、比例与跨格

自动布局 **Grid** 通过单元格排布子层。**Layout guide** 提供对齐参考。

- 按 **Shift+A** 或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Add auto layout**，选 **Flow → Grid**。设置行列数，分别调整水平和垂直间距。

- 将指针移到列上方或行左侧，点蓝色标签设置轨道尺寸。输入数值固定尺寸，选 **Hug contents** 则由内容决定。

- **Fill container** 轨道按 **fr** 分配扣除内边距、间距和固定轨道后的空间。**2fr** 的份额是 **1fr** 的两倍。

![末列固定的网格中，子层分别跨两列与两行](./assets/grid-dashboard.svg)

- 子层在跨格方向选 **Fill container**，用右栏 **Column span** 或 **Row span** 设置跨格数，也可拖动跨格手柄。

- 手动拖动轨道边界会改成固定尺寸。重新选择 **Fill container** 可恢复比例伸缩。
