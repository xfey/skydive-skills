---
name: figma-wrap-cards
title: "自动布局换行与最小、最大尺寸"
description: "用 Wrap 控制换行，用最小值与最大值限制填充子层的宽度。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [自动布局, 自动换行, 最小宽度, 最大宽度, 填充容器]
sources:
  - title: "Guide to auto layout in Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma"
  - title: "Use the horizontal and vertical flows in auto layout"
    url: "https://help.figma.com/hc/en-us/articles/31289464393751-Use-the-horizontal-and-vertical-flows-in-auto-layout"
  - title: "Figma高阶技能卡②丨掌握自动布局，你的设计生产效率才能指数级提升！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6160518.html"
  - title: "Baseline #25 – Using Auto Layout in Figma"
    url: "https://newsletter.baselinedesign.com/baseline-25-using-auto-layout-in-figma/"
---

# 自动布局换行与最小、最大尺寸

横向布局的 Wrap 将放不下的子层移到下一行，纵向布局则移到下一列。

- 按 **Shift+A** 或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Add auto layout**。选择排列方向并开启 **Wrap**，父框沿排列方向用 **Fixed** 或 **Fill container** 限定空间。

- 横向排列时，父框高度用 **Hug contents** 接纳新增行。水平 **Gap** 控制列间距，垂直 **Gap** 控制行间距。

- 子层宽度设 **Fill container**。从宽度菜单选 **Add min width** 和 **Add max width**，分别限定收缩下限和扩张上限。

![三个弹性子层换为两行，末项达到最大宽度后停止扩张](./assets/wrap-cards.svg)

- 等宽 N 项不换行的最小父宽为 **N × 最小宽度 + (N − 1) × 间距 + 左右内边距之和**。最小宽度 188 px、间距与单侧内边距均为 16 px 时，三项需 628 px。

- 每行独立分配剩余空间。末行只有一项时会扩展至上限，移除最大宽度即可铺满。
