---
name: capture-one-layer-types
title: "调整、修复与克隆图层"
description: "图层与蒙版把局部调整和像素修补分开。新版将全局背景层称为图像图层。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["图层与蒙版", "调整图层", "修复", "克隆", "Layers & Masks", "Adjustment Layer", "Heal", "Clone"]
sources:
  - title: "Overview of Layers and Masks"
    url: "https://support.captureone.com/hc/en-us/articles/360002601658-Overview-of-Layers-and-Masks"
  - title: "Repairing Layers with the Heal tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002625697-Repairing-Layers-with-the-Heal-tool"
  - title: "Repairing layers with the Clone tool"
    url: "https://support.captureone.com/hc/en-us/articles/360002635578-Repairing-layers-with-the-Clone-tool"
  - title: "AI Masking"
    url: "https://support.captureone.com/hc/en-us/articles/14055231933853-AI-Masking"
  - title: "Layers and Masks"
    url: "https://support.captureone.com/hc/zh-cn/articles/360002601658-Layers-and-Masks"
---

# 调整、修复与克隆图层

**图层与蒙版**把局部调整和像素修补分开。新版将全局背景层称为图像图层。

1. 点 **+** 添加调整图层。空蒙版需用 **B** 绘制，**新建填充图层**初始覆盖全图。图层不透明度统一控制整组调整。

2. 选**修复画笔 (Q)** 覆盖不规则痕迹。硬度可从 0–20 起调。软件自动寻找源点，把修补区域融入周围影调。

![调整 (蒙版 × 不透明度) · 修复 (融入目标明暗) · 克隆 (复制源纹理)](./assets/controls.svg)

3. 硬边接缝选**克隆画笔 (S)**。按住 **⌥**（Windows **Alt**）单击源点，再绘制目标。沿边缘绘制前先对齐源边缘。

4. 拖动箭头的源端可重新取样。选中源点后继续绘制可延伸同一修补，开始独立笔画前取消选择。
