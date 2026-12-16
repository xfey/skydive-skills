---
name: sketch-frame-pins
title: "边缘固定与相对尺寸"
description: "设置子层锚边和自动固定，分别控制位置与宽高变化。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["固定边", "自动固定", "固定尺寸", "相对尺寸"]
sources:
  - title: "Frames"
    url: "https://www.sketch.com/docs/designing/frames/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# 边缘固定与相对尺寸

选普通框架内的子层。**Layer → Pin** 管理固定边，检查器尺寸栏下方的 **Width** 和 **Height** 分别决定宽高。

- 需要旧版 Fix Size 的效果时，将对应轴设为 **Fixed**。希望尺寸跟随父框架变化时用 **Relative**。

- 图层默认固定左上。要让定宽控件贴右并留 16 点，先定位，再取消左侧固定，开启右侧固定并保留顶部固定。

![框架变宽时右侧固定边保持 16 点边距](./assets/frame-pins.svg)

- 按住 Control 点检查器的固定控件，可选 **Pin All** 或 **Pin None**。用 **Layer → Pin → Auto Pin**（⇧A）按当前位置推断固定边。

- 在框架上用 **Layer → Pin → Auto Pin Contents**（⌥⇧A）批量处理子层。新增图层或将其移到另一侧后需重新执行。

- 直接拖框架边缘观察固定效果。拖动时按住 **⌘** 会跳过内容尺寸调整。
