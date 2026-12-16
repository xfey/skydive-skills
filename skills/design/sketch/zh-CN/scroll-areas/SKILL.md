---
name: sketch-scroll-areas
title: "滚动区域与固定元素"
description: "设定视口溢出范围，嵌套不同滚动方向并固定图层或热区。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["滚动区域", "视口", "固定位置", "固定边"]
sources:
  - title: "Creating scrolling effects"
    url: "https://www.sketch.com/docs/prototyping/creating-scrolling-effects/"
  - title: "Creating fixed elements"
    url: "https://www.sketch.com/docs/prototyping/creating-fixed-elements/"
  - title: "Adding Links"
    url: "https://www.sketch.com/docs/prototyping/adding-links/"
---

# 滚动区域与固定元素

按 **F** 画框架，在 **Inspector → Prototype** 选择滚动方向。内容沿该轴超出视口才有可滚动距离。

- 顶层框架选 **Frame** 时以自身边界为视口。900 点内容放在 600 点高的视口，纵向可滚 300 点。

- 用 **Custom** 时指定视口尺寸或选择模板。自定义视口留空会导致 Mac、网页和 iOS 预览均无法滚动。

![纵向滚动框架内的固定顶栏与横向滚动区](./assets/scroll-areas.svg)

- 嵌套滚动区用子框架圈定可见范围，再选方向。让内部内容越界，例如纵向页面里放横向滚动条目。

- 选图层或热区开启 **Fix position when scrolling**，也可选 **Prototype → Fix Layer Position when Scrolling**。明确指定的固定边优先于就近吸附。

- 链接上的 **Maintain scroll position after click** 把滚动位置带到下一屏。它控制跳转后的偏移，与固定单层是不同设置。
