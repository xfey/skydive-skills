---
name: capture-one-luma-range
title: "亮度范围控制柄、衰减与边缘灵敏度"
description: "用空间蒙版与亮度区间取交集，把局部调整限定在指定影调内。"
app: capture-one
app_name: "Capture One Pro"
app_version: "16.x"
category: image
lang: zh-CN
os: [macos, windows]
tags: ["亮度范围", "显示蒙版", "衰减", "半径", "灵敏度", "Luma Range", "Display Mask", "Falloff", "Radius", "Sensitivity"]
sources:
  - title: "Creating a Luma Range Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002622857-Creating-a-Luma-Range-Mask"
  - title: "Editing the Luma Range Mask"
    url: "https://support.captureone.com/hc/en-us/articles/360002622897-Editing-the-Luma-Range-Mask"
  - title: "Combine Masks"
    url: "https://support.captureone.com/hc/en-us/articles/31021514753053-Combine-Masks"
---

# 亮度范围控制柄、衰减与边缘灵敏度

用空间蒙版与亮度区间取交集，把局部调整限定在指定影调内。

1. 创建主体蒙版。16.7 起右键图层选**蒙版交集 > 亮度范围**。较早版本选中图层后点**亮度范围**按钮。

2. 开启**显示蒙版**。上方**范围**控制柄夹住全强度区间，例如 0–255 中的 80–180，暗调在左。

![主体 (空间范围) · 范围 · 80–180 (衰减 · 60–200) · 交集 (主体中间调)](./assets/controls.svg)

3. 将下方**衰减**柄移到 60 和 200，两端各渐变 20 级。与上柄重合则硬切。**反转范围**选择相反影调。

4. **半径**按像素设边缘宽度。**灵敏度 0** 只作模糊。可从 **50** 起调，保护高反差边界。点**应用**，之后仍可重开该项微调。
