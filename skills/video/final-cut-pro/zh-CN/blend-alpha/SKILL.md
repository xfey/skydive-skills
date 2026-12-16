---
name: final-cut-pro-blend-alpha
title: "混合模式、不透明度与 Alpha 复合"
description: "按中性值选混合模式，交付时保留透明度。"
app: final-cut-pro
app_name: "Final Cut Pro"
app_version: "11+"
category: video
lang: zh-CN
os: [macos]
tags: ["混合模式", "不透明度", "Alpha 通道"]
sources:
  - title: "Apple · 使用 Alpha 通道"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver52cf382e/mac"
  - title: "Apple · 选取混合模式"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver42a1361eb/mac"
  - title: "Apple · 混合模式的类型"
    url: "https://support.apple.com/zh-cn/guide/final-cut-pro/ver007271c06/mac"
---

# 混合模式、不透明度与 Alpha 复合

上方片段提供混合色，下方合成结果提供基色。

1. 按 **Q** 连接上层。在“视频检查器 > 复合 > 混合模式”中，带 Alpha 通道的图像通常使用“正常”。

2. “正片叠底”将归一化通道值相乘，白色不改变底图。“滤色”先反相、相乘再反相，黑色不改变底图。

![上层颜色的作用，正片叠底 · 白、滤色 · 黑、差值 · 相同](./assets/diagram.svg)

3. “差值”使两层完全相同的位置变黑，可暂用它查找错位。调整后恢复需要的模式。

4. 降低“不透明度”使结果靠近背景，或按 **⌃V** 为不透明度设置动画。透明导出时隐藏不透明底层并使用 ProRes 4444。
