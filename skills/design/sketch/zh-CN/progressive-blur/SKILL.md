---
name: sketch-progressive-blur
title: "图层模糊、背景模糊与渐进模糊"
description: "选择被模糊的对象，使用线性或径向控制点调整模糊变化范围。"
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: zh-CN
os: [macos]
tags: ["图层模糊", "背景模糊", "渐进模糊", "饱和度"]
sources:
  - title: "Layer and Background Blur"
    url: "https://www.sketch.com/docs/components-and-styles/styling/effects/layer-and-background/"
  - title: "Effects"
    url: "https://www.sketch.com/docs/components-and-styles/styling/effects/"
---

# 图层模糊、背景模糊与渐进模糊

在 **Inspector → Effects → +** 选 **Layer Blur** 模糊本层，或选 **Background Blur** 模糊背后内容。点效果名旁的图标展开设置。

- 用 Background Blur 时降低填充不透明度，让背景透出。半透明彩色填充还能给结果着色。

- **Uniform Blur** 在整个区域使用同一强度。拖 **Blur** 滑块或输入数值。

![均匀、从左到右和由中心向外的模糊强度曲线](./assets/progressive-blur.svg)

- 选 **Linear Progressive Blur** 后点效果名，拖画布控制点设方向和范围，点连线增加控制点。

- 选 **Radial Progressive Blur** 后移动中心，拖外侧控制点调过渡半径。反转可交换清晰区与模糊区。

- 背景的 **Saturation** 可单独调整色彩浓度。双击该滑块恢复默认。
