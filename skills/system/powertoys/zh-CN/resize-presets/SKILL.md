---
name: powertoys-resize-presets
title: "设置 Image Resizer 预设与纵横比"
description: "预判适应、填充、拉伸三种模式的输出尺寸和裁剪范围。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["图像缩放器", "适应", "填充", "拉伸"]
sources:
  - title: "图像缩放器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/image-resizer"
---

# 设置 Image Resizer 预设与纵横比

预判适应、填充、拉伸三种模式的输出尺寸和裁剪范围。

1. 进入 **PowerToys 设置 > Image Resizer（图像缩放器）> 尺寸 > 添加新大小**。命名预设并选择像素、百分比、英寸或厘米。

2. 原图为 1600 × 900，目标框为 800 × 800 时，**适应**采用较小缩放系数，完整图像为 800 × 450。

3. **填充**采用较大缩放系数并裁去左右多余部分。**拉伸**分别缩放两个轴，会改变比例。

![适应 — 800 × 450 → 填充 — 800 × 800 裁剪 → 拉伸 — 800 × 800 变形](./assets/diagram.svg)

4. 留空一个尺寸可按比例计算。新预设选**保存**，已有预设选**更新**。

5. 在资源管理器中右键图片，用 **Image Resizer** 调整大小。选择预设，使用像素预设时可勾选只缩小不放大，避免放大小图。
