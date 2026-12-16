---
name: powertoys-zones-grid
title: "拆分与合并 FancyZones 网格"
description: "用分隔线和键盘调整行列比例，让分区适应不同尺寸的屏幕。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["FancyZones", "布局编辑器", "网格"]
sources:
  - title: "FancyZones · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/fancyzones"
---

# 拆分与合并 FancyZones 网格

用分隔线和键盘调整行列比例，让分区适应不同尺寸的屏幕。

1. 在 **PowerToys 设置 > FancyZones** 打开布局编辑器，或按 `` Win+Shift+` ``，选中目标显示器。

2. 选择**创建新布局 > 网格**。初始三列随工作区缩放。单击分区即可沿辅助线拆分。

3. 单击前按住 **Shift** 可旋转分割线。拖动分隔线手柄即可重新分配相邻区域的空间。

![网格 — 初始三列 → 拆分 — Shift 切换方向 → 合并 — 拖过相邻区域](./assets/diagram.svg)

4. 拖过多个单元格，松开后选**合并**。要去掉单个分区，可将它与相邻分区一起框选。

5. 按 **Ctrl+Tab** 进入编辑区，用 **Tab** 定位分区，按 **S** 或 **Shift+S** 拆分。聚焦分隔线后用方向键移动，按 **Delete** 合并两侧区域，再保存布局。
