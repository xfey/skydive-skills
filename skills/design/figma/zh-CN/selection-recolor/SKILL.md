---
name: figma-selection-recolor
title: "选区颜色与批量变量绑定"
description: "按颜色筛选图层，批量替换原始填充与描边，区分样式和变量引用。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [选区颜色, 颜色变量, 样式迁移, 批量换色]
sources:
  - title: "View and adjust colors in a mixed selection"
    url: "https://help.figma.com/hc/en-us/articles/360042553434-View-and-adjust-colors-in-a-mixed-selection"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "详解｜为做组件，Figma 更新了哪些功能？ | 人人都是产品经理"
    url: "https://www.woshipm.com/pd/5868812.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 选区颜色与批量变量绑定

混合选区的 **Selection colors** 按原始值、样式和变量分组显示颜色。

- 选父画框或多层，展开 **Selection colors**。每种纯色或渐变只列一次。

- 点色块行的靶心图标选中同色层。在 **Layers** 按住 **Shift** 点选排除要保留原值的层。若要扩大查找范围，可单选一层，用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Select all with same fill** 选出填充相同的层。

- 原始颜色可点色块编辑，或点 **Style** 图标打开 **Libraries**。方形色块代表变量，圆形色块代表样式。

![选中层绑定语义变量，排除层保留原始值](./assets/selection-recolor.svg)

- 已关联的颜色可点样式或变量替换引用。**Detach** 将选中的应用位置改为本地值。

- 只剩一种颜色时，直接用 **Fill** 或 **Stroke** 选择器。汇总不包含隐藏填充、蒙版和图片填充。
