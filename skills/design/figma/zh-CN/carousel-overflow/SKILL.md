---
name: figma-carousel-overflow
title: "横向与纵向滚动嵌套（Overflow）"
description: "为嵌套视口分别指定滚动轴与裁剪范围，用 Scroll to 定位子层。"
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [轮播, 横向滚动, 嵌套滚动, 滚动到目标]
sources:
  - title: "Prototype scroll and overflow behavior"
    url: "https://help.figma.com/hc/en-us/articles/360039818734-Prototype-scroll-and-overflow-behavior"
  - title: "Prototype actions"
    url: "https://help.figma.com/hc/en-us/articles/360040035874-Prototype-actions"
  - title: "Preserve scroll position in prototypes"
    url: "https://help.figma.com/hc/en-us/articles/360051747774-Preserve-scroll-position-in-prototypes"
---

# 横向与纵向滚动嵌套（Overflow）

每个滚动区域都需要独立画框，内容沿滚动方向必须超过画框边界。

- 在快捷操作 **Cmd+K**（Windows **Ctrl+K**）搜 **Frame selection** 包住横向子层。限制内框宽度，使子层总宽超过视口。滚动轴避免使用 **Hug contents**。

- 两个视口都开启 **Clip content**。在 **Prototype**（**Shift+E**）的 **Scroll behavior → Overflow** 中，内框选 **Horizontal**，外框选 **Vertical**。

- 下一项露出宽度为**视口宽度 − 首项宽度 − 间距**。结果小于等于零时，下一项完全不可见。

![视口扣除首项和间距后剩下的可见宽度](./assets/carousel-overflow.svg)

- 导航控件放在内框外。用 **On click → Scroll to** 分别指定目标子层，选 **Animate** 设置滚动过渡。

- 内容末端与视口末端重合时停止滚动。末项需靠起点对齐时，在其后预留**视口宽度 − 末项宽度**的空间。
