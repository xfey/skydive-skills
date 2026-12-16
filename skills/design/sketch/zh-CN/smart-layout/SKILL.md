---
name: sketch-smart-layout
title: "旧版智能布局与组件伸缩"
description: "设置伸展方向，在覆盖内容时保留内边距，并修正实例尺寸。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["智能布局", "组件", "覆盖", "最小宽度"]
sources:
  - title: "Smart Layout (Legacy)"
    url: "https://www.sketch.com/docs/designing/smart-layout/"
  - title: "Components"
    url: "https://www.sketch.com/docs/components-and-styles/components/"
  - title: "Athens (2025.1)"
    url: "https://www.sketch.com/changelog/athens/"
---

# 旧版智能布局与组件伸缩

选 Symbol 实例按 **⌘Return** 进入源组件。在源组件、组或框架上选 **Arrange → Smart Layout (legacy)**。2026.4 起 Symbol 改称 Component。Athens 起 ⌘L 改为添加堆栈。

- 水平伸展选 **Left to Right**、**Right to Left** 或 **Center**。文本用自动宽度，较长的覆盖内容才能推开相邻项。

- 垂直伸展选 **Top to Bottom**、**Bottom to Top** 或 **Middle**。用自动文本高度，让新增行推开后续图层。

![水平方向从中心展开，垂直方向从顶部向下延伸](./assets/smart-layout.svg)

- 把需要另一方向的图层编组，对内组单独设置 Smart Layout。隐藏嵌套实例时，父级会收回它的空间。

- 在 **Inspector → Layout** 为水平组件设最小宽度，垂直组件设最小高度。留空则允许随内容收缩。

- 需单独调整时，在同一 Arrange 子菜单选 **Pause Smart Layout**。源组件改动后若实例尺寸过时，选实例点 **Size instance to fit content**。
