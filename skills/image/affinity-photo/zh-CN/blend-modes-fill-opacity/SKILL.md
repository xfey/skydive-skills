---
name: affinity-photo-blend-modes-fill-opacity
title: "混合模式、中性值与填充不透明度"
description: "从通道值预判正片叠底、屏幕和差异的结果，并用填充不透明度调节八种特殊模式。"
app: affinity-photo
app_name: "Affinity Photo 2"
app_version: "2.5–2.6"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["混合模式", "填充不透明度", "实色混合", "正片叠底", "屏幕", "差异"]
sources:
  - title: "Affinity Photo 2 · 图层混合"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Layers/layerBlendModes.html"
  - title: "Affinity Photo 2 · 图层混合范围"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Layers/layerBlendRanges.html"
  - title: "Affinity Photo 2 · 键盘快捷方式"
    url: "https://affinity.help/photo2/zh-Hans.lproj/pages/Workspace/shortcuts.html"
---

# 混合模式、中性值与填充不透明度

从通道值预判正片叠底、屏幕和差异的结果，并用填充不透明度调节八种特殊模式。

1. 在 **图层** 面板选中上层并选择 **混合模式**。移动工具启用时，按 **⌥⇧M**（**Alt+Shift+M**）使用 **正片叠底**。不透明的归一化 RGB 通道结果为 `A*B`，白色使下方数值保持不变。

2. 按 **⌥⇧S**（**Alt+Shift+S**）选择 **屏幕**，计算式为 `1-(1-A)*(1-B)`。黑色为中性。图中用相同的两个输入值比较完全不透明时的结果。

![混合模式、中性值与填充不透明度 · 正片叠底 · 屏幕 · 差异](./assets/controls.svg)

3. 按 **⌥⇧E**（**Alt+Shift+E**）用 **差异** 检查对齐。相同值抵消为黑色，非零绝对差显示变化像素或错位边缘。LAB16 不支持此模式。

4. 使用 **实色混合** 时，点齿轮打开 **混合选项 > 填充不透明度**。比较降低填充值和用 **不透明度** 淡化最终结果的差别。颜色加深、线性加深、颜色淡化、添加、艳光、线性光及差异也有特殊填充行为。
