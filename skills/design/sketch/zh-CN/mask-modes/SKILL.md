---
name: sketch-mask-modes
title: "轮廓蒙版与透明度蒙版"
description: "控制硬边裁切、渐隐范围及同级图层是否受蒙版影响。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["轮廓蒙版", "透明度蒙版", "忽略下方蒙版", "渐变"]
sources:
  - title: "Masking shapes"
    url: "https://www.sketch.com/docs/designing/shapes/masking-shapes/"
  - title: "Gradients"
    url: "https://www.sketch.com/docs/components-and-styles/styling/gradients/"
---

# 轮廓蒙版与透明度蒙版

选形状后用 **Layer → Mask → Use as Mask**（⌃⌘M）。在生成的 **Layer List** 层序中，受蒙版影响的内容位于蒙版上方。

- 若用形状裁图，先在图片上方画形状，全选两层后用 **Layer → Mask → Mask Selection**。Sketch 会编组并把蒙版移到下方。

- **Outline Mask** 只看轮廓。关闭可见填充仍按原边界裁切。在组内移动图片即可调整取景。

![相同轮廓在两种模式下分别得到硬边裁切和连续渐隐](./assets/mask-modes.svg)

- 选蒙版后用 **Layer → Mask → Mask Mode → Alpha Mask**。将渐变填充两端的不透明度设为 100% 和 0% 实现渐隐。

- 若两端都完全不透明，换颜色也不会渐隐。向内拖全透明色标可让内容更早消失。

- 将蒙版与目标编组以限制作用范围。在上方同级层选 **Layer → Mask → Ignore Underlying Mask** 可单独排除该层。
