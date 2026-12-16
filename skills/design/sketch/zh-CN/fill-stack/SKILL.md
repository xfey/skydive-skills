---
name: sketch-fill-stack
title: "多重填充与渐变色标"
description: "在图片填充上叠加半透明渐变，用键盘精确定位色标。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["填充", "渐变", "图片填充", "不透明度"]
sources:
  - title: "Fills"
    url: "https://www.sketch.com/docs/components-and-styles/styling/fills/"
  - title: "Gradients"
    url: "https://www.sketch.com/docs/components-and-styles/styling/gradients/"
  - title: "Managing style properties"
    url: "https://www.sketch.com/docs/components-and-styles/styling/managing-style-properties/"
---

# 多重填充与渐变色标

每点一次 **Inspector → Fills → +** 新增一层填充。拖动行内空白处改叠放顺序。上层完全不透明时会挡住下层。

- 点底层色块选 **Image fill → Choose Image**，也可把文件拖到预览。**Stretch** 拉伸比例，**Tile** 重复平铺。

- 上层选 **Linear**、**Radial** 或 **Angular**。降低这一行的不透明度露出图片。图层不透明度会影响合成后的整体。

![底层图片叠加三个不透明度不同的渐变色标](./assets/fill-stack.svg)

- 点画布渐变线新增色标，在 Color 面板选中色标改颜色与不透明度。十六进制 **#FF000080** 表示约 50% 不透明的红色。

- 用 **Tab** 切换色标，**←/→** 微调 1%，**⇧←/→** 调整 10%。按 **=** 将中间色标放到相邻两点正中。

- 开关单行可对比效果，按 Control 点选 **Remove** 删除。**⇧X** 交换填充与描边，半透明渐变填充转为描边后会完全不透明。
