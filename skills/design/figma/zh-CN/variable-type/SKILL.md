---
name: figma-variable-type
title: "可变字体的字重、字宽轴与文字样式复用"
description: "按字体支持的轴调整字宽、字重与光学字号，并将轴参数保存为文字样式。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [可变字体, 字宽轴, 字重轴, 文字样式]
sources:
  - title: "Use variable fonts"
    url: "https://help.figma.com/hc/en-us/articles/5579502031511-Use-variable-fonts"
  - title: "Create and apply text styles"
    url: "https://help.figma.com/hc/en-us/articles/360039957034-Create-and-apply-text-styles"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 可变字体的字重、字宽轴与文字样式复用

可变字体允许在连续区间内调整参数。可用轴及其范围由字体决定。

- 选文字层，使用字体的可变版本，打开 **Typography → Type settings → Variable**。静态版本没有该标签页。用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Select all with same font** 查找可共用轴设置的同字体图层。

- **Weight** 控制笔画粗细，**Width** 在字号不变时调整字形宽度。可拖滑块预览，也可输入精确值。

- 文本框限宽并设 **Auto height** 观察换行变化。可按 **Cmd+D**（Windows **Ctrl+D**）复制图层，对比不同轴参数组合。

![字宽压缩，大写字母高度保持一致](./assets/variable-type.svg)

- 字体支持 **Optical size** 时，可按实际阅读尺寸调整字形细节。字重和光学字号会影响字符占宽，需复查换行。

- 从 **Typography** 打开样式选择器，点 **+**，命名并点 **Create style**。其他文字层可从同一选择器应用样式。
