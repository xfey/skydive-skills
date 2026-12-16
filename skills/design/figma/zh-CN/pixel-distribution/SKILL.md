---
name: figma-pixel-distribution
title: "水平等距分布与像素吸附"
description: "计算小数间距，控制像素吸附，并在等距分布时保留两端边界。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [像素吸附, 水平等距分布, 半像素, 对齐]
sources:
  - title: "Adjust alignment, rotation, position, and dimensions"
    url: "https://help.figma.com/hc/en-us/articles/360039956914-Adjust-alignment-rotation-position-and-dimensions"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
  - title: "用了两年figma，总结的这几个小技巧让我的效率提升一大截！ | 人人都是产品经理"
    url: "https://www.woshipm.com/pd/5572215.html"
---

# 水平等距分布与像素吸附

**Distribute horizontal spacing** 固定最外侧两端。单个间距等于剩余宽度除以间隙数。

- 在普通画框中选至少三层。从选区总宽扣除各层宽度之和，再除以**图层数减 1**。

- **Main menu → Preferences → Snap to pixel grid** 控制各设计文件的整像素吸附。需要精确小数间距时关闭。

- 在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Distribute horizontal spacing**。例如剩余宽度 23 px，分两段后各为 11.5 px。

![总宽增加 1 px 后，两侧间隙从 11.5 px 变为 12 px](./assets/pixel-distribution.svg)

- 放大后按 **Shift+'** 显示像素网格。网格显隐和像素吸附是独立设置。

- 若需整数等距，移动最外侧边界使剩余宽度可整除，再执行分布。边界不能动时，可让相邻间距相差 1 px。
