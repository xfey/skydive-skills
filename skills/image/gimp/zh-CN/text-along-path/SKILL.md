---
name: gimp-text-along-path
title: "文字对齐路径与弯曲字形填充"
description: "沿贝塞尔引导线弯曲字形轮廓，填充新生成的路径。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["文字对齐路径", "贝塞尔", "填充路径", "排版", "绘画文字"]
sources:
  - title: "GIMP 3.0 — Text along Path"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-layer-text-along-path.html"
  - title: "GIMP 3.0 — Paths and Text"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-paths-and-text.html"
---

# 文字对齐路径与弯曲字形填充

此命令生成新路径。引导线和源文字都不会自动变成弯曲的像素层。

`图层 > 文字对齐路径`

1. 先按 **B** 画开放引导线。在路径中选中它，在图层中选单个文字层，再执行命令。
2. 检查新生成的字形路径。方向反了可从反端重画引导线并重新生成。
3. 急弯处字形拥挤时调源文字字距或字号。平滑引导线控制柄可避免突然转向。

![贝塞尔引导线 · 源文字 · 弯曲字形](./assets/diagram.svg)

4. 选生成的轮廓，在新透明层上用`编辑 > 填充路径`填充。隐藏原来沿直线排列的文字层。
5. 在 XCF 保留原引导线和文字。以后任一项改变都需要重新转换和填充。
