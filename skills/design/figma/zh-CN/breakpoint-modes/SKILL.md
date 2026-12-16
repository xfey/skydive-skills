---
name: figma-breakpoint-modes
title: "间距、圆角与响应式排版的数值变量"
description: "把布局与排版字段绑定到数值变量，按父画框模式切换断点参数。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [变量模式, 响应式断点, 间距, 圆角, 字号]
sources:
  - title: "Create and manage variables and collections"
    url: "https://help.figma.com/hc/en-us/articles/15145852043927-Create-and-manage-variables-and-collections"
  - title: "Apply variables to designs"
    url: "https://help.figma.com/hc/en-us/articles/15343107263511-Apply-variables-to-designs"
  - title: "Modes for variables"
    url: "https://help.figma.com/hc/en-us/articles/15343816063383-Modes-for-variables"
  - title: "11 uses for variables beyond light and dark mode"
    url: "https://www.alicepackarddesign.com/blog/uses-for-variables-beyond-light-and-dark-mode"
  - title: "详解｜为做组件，Figma 更新了哪些功能？ | 人人都是产品经理"
    url: "https://www.woshipm.com/pd/5868812.html"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 间距、圆角与响应式排版的数值变量

Figma Design 按模式取值，单独调整画框宽度不会切换模式。集合需支持多模式。

- 在 **Variables → More options → Create collection** 建集合。为内边距、间距、圆角、字号、行高等需独立控制的字段分别创建 **Number** 变量。

- **New variable mode** 从首列复制初值。按断点填写各列，将常用模式放在首列作为默认值。

- 点入支持数值变量的输入框，按 **=** 打开变量选择器。分别绑定 **Padding**、**Gap** 与 **Corner radius**。自由布局画框可用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Add auto layout** 显示间距字段。

![同一面板在两种模式下的五个属性值](./assets/breakpoint-modes.svg)

- 分别绑定 **Font size** 和像素单位的 **Line height**。父框在 **Appearance → Apply variable mode** 选模式，设为 **Auto** 的子层继承该值。

- 拖动画布上的内边距或间距控件会解除数值绑定。要保留绑定，请在 **Variables** 修改变量值。
