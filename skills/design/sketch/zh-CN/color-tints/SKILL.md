---
name: sketch-color-tints
title: "颜色变量、预设与着色"
description: "关联色样，替换颜色时保留透明度，用纯色 Tint 统一嵌套组件配色。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["颜色变量", "全局色样", "文档预设", "着色"]
sources:
  - title: "Color Variables"
    url: "https://www.sketch.com/docs/components-and-styles/color-variables/"
  - title: "The Color Panel"
    url: "https://www.sketch.com/docs/components-and-styles/styling/the-color-panel/"
  - title: "Tints"
    url: "https://www.sketch.com/docs/components-and-styles/styling/tints/"
---

# 颜色变量、预设与着色

点开**检查器色块**，选纯色并新增 Color Variable，命名后点 **Add**。本地变量在本文档内同步，跨文档共享用 Library。

- 关联色样从 **Variables** 选择。渐变色样可从 Color 面板的预设列表选择。**document preset** 限当前文件，**global preset** 可在本机各文件中选用。

- 用吸管（⌃C）悬停在关联颜色上，按 **⇧** 点击可直接引用变量。本地变量在选择器用 **Edit → Update**，共享变量按住 Control 点选 **Open in Library**。

![变量改变色相，统一着色后仍保留三档不透明度](./assets/color-tints.svg)

- 用 **Edit → Find and Replace Color** 映射已有颜色。在 **Replace with** 选变量，并开启 **Preserve original opacity** 保留各自透明度。

- 对组、框架、图形或实例选 **Inspector → Effects → Tint**，用纯色统一着色。描边和半透明区域仍保留相对覆盖程度。

- 在父级源组件内先给嵌套实例加默认 Tint，父级实例的检查器才会提供对应的颜色覆盖项。
