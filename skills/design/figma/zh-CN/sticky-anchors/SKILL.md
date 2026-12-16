---
name: figma-sticky-anchors
title: "吸顶、固定定位与 Scroll to 锚点跳转"
description: "设置滚动行为与吸顶遮挡顺序，为页内跳转目标预留顶部空间。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [吸顶, 锚点跳转, 页内滚动, 原型]
sources:
  - title: "Prototype scroll and overflow behavior"
    url: "https://help.figma.com/hc/en-us/articles/360039818734-Prototype-scroll-and-overflow-behavior"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Use the actions menu in Figma Design"
    url: "https://help.figma.com/hc/en-us/articles/23570416033943-Use-the-actions-menu-in-Figma-Design"
---

# 吸顶、固定定位与 Scroll to 锚点跳转

滚动设置分两级。视口的 **Overflow** 决定滚动方向，子层的 **Position** 决定跟随方式。

- 可先选内容，用快捷操作 **Cmd+K**（Windows **Ctrl+K**） → **Frame selection** 创建视口，再缩小画框高度。开启 **Clip content**，按 **Shift+E** 选 **Scroll behavior → Overflow → Vertical**。

- **Scroll with parent** 随内容滚动。**Fixed** 从开始就固定。自动布局内先用 **Ignore auto layout** 让需要固定的子层脱离排版。

- **Sticky** 滚到父框顶部时吸附，直接父框离开时一起移走。要在整个视口持续吸顶，使用直接子层并在 **Layers** 中上移。

![目标顶部内边距等于吸顶高度加留白时，内容不会被挡住](./assets/sticky-anchors.svg)

- 在 **Interactions → + → On click → Scroll to** 中选可滚动画框的直接子层。更深层目标可直接拖线连接。选择 **Instant** 或 **Animate**。

- 跳转至带顶部内边距的外框，内边距取吸顶高度加留白。滚动止于内容边界，末个锚点可能需额外底部空间。
