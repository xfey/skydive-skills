---
name: figma-avatar-stack
title: "自动布局负间距与画布堆叠顺序"
description: "用明确的负间距控制重叠量，在画布上切换首项或末项置顶。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [负间距, 堆叠顺序, 重叠, 自动布局]
sources:
  - title: "Use the horizontal and vertical flows in auto layout"
    url: "https://help.figma.com/hc/en-us/articles/31289464393751-Use-the-horizontal-and-vertical-flows-in-auto-layout"
  - title: "Use auto layout with CSS Flexbox in mind"
    url: "https://help.figma.com/hc/en-us/articles/42031586813719-Use-auto-layout-with-CSS-Flexbox-in-mind"
  - title: "Figma高阶技能卡②丨掌握自动布局，你的设计生产效率才能指数级提升！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6160518.html"
---

# 自动布局负间距与画布堆叠顺序

画布堆叠只改变重叠子层的绘制顺序，**Layers** 中的排列保持不变。

- 按 **Shift+A** 或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Add auto layout**。**Horizontal** 沿 X 轴重叠，**Vertical** 沿 Y 轴重叠。

- **Gap** 可填负数。**−12** 表示相邻边界重叠 12 px。**Auto** 间距可能只收缩到零，要重叠需直接输入负值。

- 使用 **Hug contents** 且不换行时，总长度为各项尺寸之和加（项数 − 1）× 间距，再加两端内边距。四项各 40 px、间距 −12 px 时，不含内边距共占 124 px。

![图层顺序相同，画布遮挡顺序相反](./assets/avatar-stack.svg)

- 打开 **Auto layout settings → Canvas stacking**，选 **First on top** 让首项盖住后续同级层。

- **Last on top** 让末项置顶。可用 **Inside** 描边在各项边界内分隔重叠轮廓。
