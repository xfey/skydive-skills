---
name: lightroom-classic-lens-corrections
title: "镜头配置文件、移除色差与去边"
description: "镜头校正分别处理光学扭曲、暗角与高反差边缘的色边。"
app: lightroom-classic
app_name: "Adobe Lightroom Classic"
app_version: "16.0+"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["镜头校正", "配置文件", "色差", "去边"]
sources:
  - title: "如何在 Lightroom Classic 中修饰照片"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/retouch-photos.html"
  - title: "如何使用 Lightroom CC 2015.6 校正照片中扭曲的水平透视和垂直透视"
    url: "https://helpx.adobe.com/cn/lightroom-classic/desktop/process-and-develop-photos/guided-upright-perspective-correction.html"
---

# 镜头配置文件、移除色差与去边

在**修改照片 > 镜头校正 > 配置文件**勾选**启用配置文件校正**。核对制造商、型号与配置文件，再做变换。

1. **扭曲**与**晕影**设为 100 时应用配置文件的标准补偿，可单独调低。部分 Raw 内嵌的校正无法关闭。

2. 勾选**移除色差**处理横向红绿或蓝黄色边。在 100% 或更大倍率查看边角的高反差轮廓。

![扭曲 · 晕影 · 紫边](./assets/controls.svg)

3. 仍有紫边或绿边时进入**手动 > 去边**，用滴管点彩色细边。只把对应数量提高到色边刚消失。

4. 拖色相范围端点保护真实颜色。按 **Option**（Windows **Alt**）调数量以单看受影响边缘。邻近纹理褪色时收窄范围。
