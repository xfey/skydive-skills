---
name: capture-one-panorama
title: "全景重叠率、投影与拼接尺寸"
description: "全景拼接把有重叠的多张 RAW 投影到同一表面，输出线性 DNG。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["拼接全景图", "球面", "圆柱", "透视", "Stitch to Panorama", "Spherical", "Cylindrical", "Panini", "Perspective"]
sources:
  - title: "Panorama Stitching overview"
    url: "https://support.captureone.com/hc/en-us/articles/4410022364433-Panorama-Stitching-overview"
  - title: "Panorama Stitching Best Practice"
    url: "https://support.captureone.com/hc/en-us/articles/4413050000785-Panorama-Stitching-Best-Practice"
---

# 全景重叠率、投影与拼接尺寸

全景拼接把有重叠的多张 RAW 投影到同一表面，输出线性 DNG。

1. 锁定焦距、焦点、光圈和曝光。尽量绕镜头入瞳旋转，相邻画面保留 **20–40%** 重叠。

2. 选 RAW 序列，右键选**拼接全景图**。先在预览比较投影，再决定输出尺寸。

![重叠 (20–40%) · 圆柱 (单排宽视场) · 球面 (多排拼接)](./assets/controls.svg)

3. 多排用**球面**，超过约 100° 的单排用**圆柱**。较窄视场试**透视**，需保留竖线和中央消失点时用 **Panini**。

4. 查看预计像素尺寸。降低**拼接尺寸**可减小 DNG。点**拼接**，完成后用**裁剪**去掉不规则边界。
