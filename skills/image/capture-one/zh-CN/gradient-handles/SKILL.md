---
name: capture-one-gradient-handles
title: "线性与径向渐变蒙版的控制柄"
description: "边界线的间距决定过渡宽度，中线标出一半强度的位置。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["线性渐变", "径向渐变", "向内绘制蒙版", "Linear Gradient", "Radial Gradient", "Draw Mask Inside"]
sources:
  - title: "Editing the Linear Gradient Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002626538-Editing-the-Linear-Gradient-Mask"
  - title: "Creating a Radial Gradient Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002619037-Creating-a-Radial-Gradient-Mask"
  - title: "Editing the Radial Gradient Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002627458-Editing-the-Radial-Gradient-Mask"
  - title: "Combine Masks"
    url: "https://support.captureone.com/hc/en-us/articles/31021514753053-Combine-Masks"
---

# 线性与径向渐变蒙版的控制柄

边界线的间距决定过渡宽度，中线标出一半强度的位置。

1. 在**图层与蒙版**按 **L**，从强端拖向零强度端。创建时按住 **Shift**，角度按 45° 步进。

2. 按住 **⌥**（Windows **Alt**）拖外线只动这一侧。改按 **Shift** 可围绕中线对称缩放。

![线性 (100% → 50% → 0%) · 单边移动 (中心线固定) · 径向 (内外过渡环)](./assets/controls.svg)

3. 按 **T** 从中心拖出径向蒙版。起笔时按 **Shift** 画正圆，按 **⌥**（Windows **Alt**）从角点起画。

4. 右键径向光标，切换**向内绘制蒙版**决定填充方向。按住 **Shift** 拖内环或外环，固定中环并改变羽化。
