---
name: powertoys-zones-canvas
title: "用 FancyZones 画布定位重叠分区"
description: "独立摆放矩形分区，按像素微调位置和边缘。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["FancyZones", "画布", "重叠"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/fancyzones"
---

# 用 FancyZones 画布定位重叠分区

独立摆放矩形分区，按像素微调位置和边缘。

1. 按 `` Win+Shift+` ``，选择**创建新布局 > 画布**。编辑器最初只有一个独立分区。

2. 添加分区后拖动内部来移动，从边缘拖动来缩放。其他矩形的位置保持不变。

3. 用 **Ctrl+Tab** 在对话框与画布间切换。方向键每次移动 10 像素，**Ctrl+方向键** 每次移动 1 像素。

![画布 — 允许自由重叠 → 移动 — 10 或 1 像素 → 缩放 — 每边变化 5 像素](./assets/diagram.svg)

4. 用 **Shift+方向键** 每次调整尺寸 10 像素，两侧各变 5 像素。**Ctrl+Shift+方向键** 让每侧仅变 1 像素。

5. 保存并选用布局。在 **PowerToys 设置 > FancyZones > 多个区域重叠时**指定拖到重叠部分时如何选区。
