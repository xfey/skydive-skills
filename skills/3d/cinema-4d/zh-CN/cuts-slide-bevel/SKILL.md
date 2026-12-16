---
name: cinema-4d-cuts-slide-bevel
title: "循环切割、滑动边与实时倒角"
description: "通过插入循环边、重新分布已有点或生成倒角来控制支撑边。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["滑动", "倒角变形器", "循环切割", "倒角", "细分"]
sources:
  - title: "Cinema 4D 2026 · Path/Loop Cut · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLKNIFEPATH-MDATA_MAINGROUP.html"
  - title: "Cinema 4D 2026 · Slide Tool"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/XSLIDETOOL.html"
  - title: "Cinema 4D 2026 · Bevel Tool · Tool Option"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/XBEVELTOOL-MDATA_BEVEL_GROUP_OPTION.html"
  - title: "Cinema 4D 2026 · Bevel Deformer"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OBEVEL.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 循环切割、滑动边与实时倒角

通过插入循环边、重新分布已有点或生成倒角来控制支撑边。

- 在可编辑多边形上依次按 **K~L**。循环沿四边面推进，路径可指定走向。设置切割次数，按比例偏移 50% 可居中切割。

- 选边后按 **M~O** 沿相邻面滑动。拖动时按 **⌘**（Windows **Ctrl**）复制边，按 **⇧** 则沿法线推移。

![循环切割 (K~L) · 倒角 (M~S) · 细分 (圆弧截面)](./assets/controls.svg)

- **M~S** 启用倒角。固定距离使宽度不随边长变化。提高细分数增加截面分段，短边附近启用限制。

- 需要随时改宽度时，选中网格后 **⇧+单击**倒角变形器。按角度或边选集限制范围，放在细分曲面之前让新增边参与平滑。
