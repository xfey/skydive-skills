---
name: figma-responsive-card
title: "嵌套自动布局的 Fill、Hug、Fixed 与忽略自动布局"
description: "逐层设置宽高的填充、适应与固定规则，用约束定位脱离自动布局的图层。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [自动布局, 填充容器, 适应内容, 绝对定位, 固定尺寸, Auto Layout]
sources:
  - title: "Guide to auto layout in Figma"
    url: "https://help.figma.com/hc/en-us/articles/360040451373-Guide-to-auto-layout-in-Figma"
  - title: "Create a responsive card with auto layout and constraints"
    url: "https://help.figma.com/hc/en-us/articles/18894664907287-Create-a-responsive-card-with-auto-layout-and-constraints"
  - title: "Figma高阶技能卡②丨掌握自动布局，你的设计生产效率才能指数级提升！ | 人人都是产品经理"
    url: "https://www.woshipm.com/share/6160518.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 嵌套自动布局的 Fill、Hug、Fixed 与忽略自动布局

两个轴独立计算。父框可提供确定宽度，同时让高度随内容变化。

- 选中同级图层，按 **Shift+A** 或在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Add auto layout**。每层分别设置 **Horizontal** 或 **Vertical**。

- **Fixed** 固定尺寸。**Hug contents** 根据排版内子层、间距和内边距计算尺寸。子层设 **Fill container** 后，该轴需要确定的可用空间，父框不能继续沿同轴适应内容。

- **Fill container** 在可伸缩的同级层之间分配剩余空间。嵌套文字逐层将外框宽度设为 Fill，高度设 **Hug contents**，文字用 **Auto height**。

![父框、横排与文字列的宽高规则](./assets/nesting.svg)

- 子层开启 **Ignore auto layout** 后不参与间距与父框尺寸计算。先在 **Position → Constraints** 选锚点，再设置 **X/Y**，遮挡关系由 **Layers** 控制。

- 仅有一列填充时，从父宽扣除左右内边距、固定宽度与间距。若缩窄时停止收缩，检查中间各层的固定宽度和最小值。

![父框变窄时填充列收缩，脱离排版的图层保持偏移](./assets/reflow.svg)
