---
name: figma-tabular-prices
title: "OpenType 等宽数字与文字样式复用"
description: "设置数字字宽和对齐方式，保存可复用的排版属性，单独控制文本框尺寸。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [OpenType, 等宽数字, 文字样式, 齐线数字]
sources:
  - title: "Explore text properties"
    url: "https://help.figma.com/hc/en-us/articles/360039956634-Explore-text-properties"
  - title: "Create and apply text styles"
    url: "https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles"
  - title: "Use OpenType features"
    url: "https://help.figma.com/hc/en-us/articles/4913951097367-Use-OpenType-features"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# OpenType 等宽数字与文字样式复用

比例数字按字形分配宽度，等宽数字的占位宽度相同，替换数字时相邻数字不会移动。

- 选中文字，打开 **Typography → Type settings → Details → Numbers**。选项由字体支持的 OpenType 特性决定。批量调整前，用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Select all with same font** 核对使用相同字体的文字层。

- 在 **Style** 选 **Monospace uppercase/lining**，让数字等宽且沿基线排列。Old-style 数字则会有高低变化。

- 用等长的 1 和 8 对照占位。小数列应统一小数位数、对齐文本框右边界，并将文字右对齐。

![等宽数字让 1 与 8 占据相同列宽](./assets/tabular-prices.svg)

- 在 **Typography** 打开样式选择器，点 **+**，命名后点 **Create style**。

- 从同一选择器应用已保存样式。文本框宽度和对齐方式在各层单独设置。
