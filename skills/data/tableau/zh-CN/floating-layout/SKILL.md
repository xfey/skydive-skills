---
name: tableau-floating-layout
title: "浮动定位、对象层次与像素微调"
description: "精确定位叠加对象，控制仪表板尺寸与对象边界的关系。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["浮动", "平铺", "布局", "网格"]
sources:
  - title: "Tableau · 设置仪表板大小和布局"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_organize_floatingandtiled.htm"
  - title: "Tableau · 设置仪表板对象的格式"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/Formatting_Dashboard_Objects.htm"
  - title: "Tableau · 创建仪表板"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/dashboards_create.htm"
---

# 浮动定位、对象层次与像素微调

浮动对象在仪表板上拥有独立矩形区域，移动时下方平铺布局保持原位。

1. 在**仪表板 → 大小**选**固定大小**可精确叠放。**范围**限制缩放边界，**自动**跟随可用窗口大小。

2. 选**浮动**或按住 `Shift` 拖入对象。在**布局 → 项目分层结构**中选中被遮挡项并调整前后层次。

![平铺 · 浮动 · 调整大小](./assets/controls.svg)

3. 在**布局**中以左上角为原点编辑 X、Y，再设置宽度和高度。用**仪表板 → 显示网格**对齐相邻边缘。

4. 方向键移动选中浮动项 1 像素，按住 `Shift` 则移动 10 像素。再按 `⌥`（Windows 为 `Alt`）可按相同步长调整尺寸。
