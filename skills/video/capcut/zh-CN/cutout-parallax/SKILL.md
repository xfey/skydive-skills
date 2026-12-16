---
name: capcut-cutout-parallax
title: "自定义抠像与分层视差"
description: "用自定义抠像细修前景，补齐背景空洞，再让远近两层以不同速度移动。"
app: capcut
app_name: "剪映专业版"
category: video
lang: zh-CN
os: [macos, windows]
tags: [照片视差, 自定义抠像, 照片运镜, 关键帧, 立体感]
sources:
  - title: "CapCut PC Pro Custom Removal: Cut Out Any Object Like a Pro! · Creative Suite Tutorials"
    url: "https://www.youtube.com/watch?v=OT1NWJejWgg"
  - title: "剪映抠像完整教程！智能、自定义、色度抠像三种方法一次全搞懂 · 数字丛林"
    url: "https://www.youtube.com/watch?v=bs8-4bkpsPg"
  - title: "How to Create Stunning 3D Parallax Effect in CapCut PC · Simply Put"
    url: "https://www.youtube.com/watch?v=VVcwPKiTrfQ"
  - title: "CapCut 2.5D Parallax Effect Tutorial (PC) | Turn Any Photo Into 3D · CapCutt Tutorials"
    url: "https://www.youtube.com/watch?v=Owq0gTLYYig"
---

# 自定义抠像与分层视差

视差来自前后景不同的运动幅度。起点先对齐两层，根据位移较大的一层预留画边余量。

1. 复制原图到上轨并对齐。上层选 `画面 > 抠像 > 自定义抠像`，用 **智能画笔** 标出前景，再用橡皮擦去内部多选区域。

2. 暂时隐藏抠像层。底图换成同机位空景，或在底图用 **智能消除** 去掉主体，避免前景移开后露出第二道轮廓。

![前景放大的速度快于背景](./assets/tracks.svg)

3. 在 `画面 > 基础` 给底图 **缩放** 打关键帧，三秒内从 **105% 到 110%**。上层同一时间从 **100% 到 116%**。

4. 1080p 画布上可先试前景末帧横移 **25 像素**。有固定接触点时，同步调节 **位置** 与缩放关键帧，让该点保持不动。
