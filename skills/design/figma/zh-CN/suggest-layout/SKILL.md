---
name: figma-suggest-layout
title: "自动布局推断与嵌套画框修正（Suggest auto layout）"
description: "从自由排版推断自动布局分组，逐层修正排列方向、嵌套与尺寸规则。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [建议自动布局, 排列方向, 自由布局, 嵌套画框]
sources:
  - title: "Toggle on auto layout in designs"
    url: "https://help.figma.com/hc/en-us/articles/5731482952599-Toggle-on-auto-layout-in-designs"
  - title: "Use the horizontal and vertical flows in auto layout"
    url: "https://help.figma.com/hc/en-us/articles/31289464393751-Use-the-horizontal-and-vertical-flows-in-auto-layout"
  - title: "Guide to auto layout in Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma"
  - title: "Baseline #25 – Using Auto Layout in Figma"
    url: "https://newsletter.baselinedesign.com/baseline-25-using-auto-layout-in-figma/"
---

# 自动布局推断与嵌套画框修正（Suggest auto layout）

**Suggest auto layout** 可一次生成多个嵌套画框。复杂排版适合分区处理。

- 需要保持同组的图层先按 **Shift+A** 建立自动布局，明确设置排列方向和间距。

- 选外框，按 **Control+Shift+A**（Windows **Ctrl+Alt+Shift+A**），在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Suggest auto layout**，或右击选 **More layout options → Suggest auto layout**。

- 展开 **Layers**，把位置错误的子层拖到正确父层。横向与纵向识别有误时修改 **Flow**。

![弹性子层吸收宽度变化，嵌套组保持内部间距](./assets/suggest-layout.svg)

- 若某层推断错误，只选错的画框，按 **Option+Shift+A**（Windows **Alt+Shift+A**）移除该层自动布局，再给目标图层重新指定排列。

- 可伸缩子层选 **Fill container**，随内容定宽的组选 **Hug contents**。按 **V** 调整尺寸，排查意外固定的宽高。
