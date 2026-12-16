---
name: pixelmator-pro-warp-grid
title: "变形群组、网格分割与置换映射"
description: "用自定网格弯曲图层，或根据灰度来源置换像素。"
app: pixelmator-pro
app_name: "Pixelmator Pro"
app_version: "5.0"
category: image
lang: zh-CN
os: [macos]
tags: ["变形", "扭曲", "置换映射"]
sources:
  - title: "在 Mac 版 Pixelmator Pro 中使图层变形"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/md49514rvgv2/mac"
  - title: "Mac 版 Pixelmator Pro 中的扭曲效果"
    url: "https://support.apple.com/zh-cn/guide/pixelmator-pro/pixrw43z36ln/mac"
---

# 变形群组、网格分割与置换映射

1. 在 Pixelmator Pro 中选中图层，选“编辑 > 变形”。选择类型后图层进入变形群组。此网格工具需要订阅 Apple 创作坊。

2. “弯曲”左拖向下，右拖向上，也可移动绿色控制柄。柱形不提供弯曲。“水平”和“垂直”改变看起来较近的一侧。

3. 在画布下方选“更多 > 分割为网格”，选择 3×3、4×4 或 5×5，拖移交点。局部加密可另添水平或垂直分割。

![网格 / 局部弯曲 / 灰度置换](./assets/diagram.svg)

4. “更多 > 设定内容区域”限定拉伸到变形区域的源内容。点按“完成”。连按群组顶层可重新编辑。

5. 按纹理扭曲时按 `F`，在“添加效果 > 扭曲”中选置换映射。载入灰度图，以角度设方向、数量设位移量。

6. 提高平滑度使贴图变化柔和。局部径向变形可改选凹凸、收缩或旋转，定位效果绳并调整半径。
