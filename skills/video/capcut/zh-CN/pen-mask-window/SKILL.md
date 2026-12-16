---
name: capcut-pen-mask-window
title: "钢笔蒙版的闭合路径、反转与羽化"
description: "沿不规则轮廓绘制闭合路径，反转保留区域，用羽化修整换背景的边缘。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [钢笔蒙版, 自定义蒙版, 反转, 羽化, 换背景]
sources:
  - title: "How To Use The Pen Tool For Masking In CapCut (Easy Guide) · Ash's Tutorials"
    url: "https://www.youtube.com/watch?v=Z5kVm02qkFk"
  - title: "剪映电脑版 - 新增功能：钢笔蒙版 使用不规则形状的蒙版替换背景/调整素材中某一部分的颜色 · 桃李芬芳"
    url: "https://www.youtube.com/watch?v=Y3XTNYm8STk"
  - title: "我如何用 3 个步骤掌握剪映专业版的「钢笔蒙版」功能？ · AI Toolbox"
    url: "https://www.youtube.com/watch?v=2O9ZZrMpYs8"
---

# 钢笔蒙版的闭合路径、反转与羽化

闭合路径把画面分成内外两个区域。上层透明的位置会显示下层画面。

1. 原素材放在替换层上方。选上层打开 `画面 > 蒙版 > 钢笔`，放大播放器，沿目标轮廓依次单击，在每个转折处落点。

2. 点回起点闭合路径。默认保留内部时，点 **反转** 即可挖空内部。直线段只需要首尾两个顶点。

![闭合路径、反转开口与下层显示范围](./assets/comparison.svg)

3. 先拖动顶点精修轮廓，再逐渐增加 **羽化**。仍有残边时，将路径向残边外侧微移，保持窄幅过渡。

4. 单独调整下层构图。要保留开口中的前景细节，在顶层放同步原片副本，再用一条闭合路径只保留这些细节。

![钢笔蒙版限定的局部替换前后](./assets/before-after.png)
