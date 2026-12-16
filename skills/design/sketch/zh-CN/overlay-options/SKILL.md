---
name: sketch-overlay-options
title: "浮层锚点、触发与关闭"
description: "让浮层相对屏幕或触发层定位，控制外部点击与多层叠放。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["浮层", "背景遮罩", "原点", "偏移", "触发器"]
sources:
  - title: "Using Overlays"
    url: "https://www.sketch.com/docs/prototyping/overlays/"
  - title: "Adding Links"
    url: "https://www.sketch.com/docs/prototyping/adding-links/"
---

# 浮层锚点、触发与关闭

选目标框架，启用 **Inspector → Prototype → Set as overlay**。点 **Aligned to View** 打开 **Overlay Options**。

- 选 **View** 相对屏幕定位，选 **Layer** 跟随触发层。用 **Origin** 九宫格选锚点，再设水平和垂直 **Offset**。

- 用 **Backdrop → Color** 压暗背景或用 **Blur** 柔化。外部点击在 **Interactions** 选 **None** 无响应，**Closes Overlay** 关闭浮层，**Allow All** 保留未遮挡链接的交互。

![相对视图居中与跟随触发层定位的区别](./assets/overlay-options.svg)

- 用 **I** 将图层连到该框架。触发方式选 **Tap**、**Hover**、**Press** 或 **Toggle on Tap**。Press 松开即消失，Toggle 再点才关闭。

- 在 **Target Overlay** 对单个链接或热区覆盖对齐方式。可拖画布上的半透明预览。以后修改默认值不会覆盖这些单独设置。

- 在新交互开启 **Close existing overlays** 会先关闭已打开的浮层。关闭此项可叠放多个浮层。
