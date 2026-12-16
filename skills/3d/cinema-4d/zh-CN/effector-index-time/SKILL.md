---
name: cinema-4d-effector-index-time
title: "按克隆索引使用步幅、公式与时间效果器"
description: "分别按克隆次序、表达式或经过的秒数驱动同一变换。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["运动图形", "效果器", "步幅", "公式", "时间"]
sources:
  - title: "Cinema 4D 2026 · Step · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OESTEP-ID_MG_BASEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Formula · Effector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEFORMULA-ID_MG_BASEEFFECTOR_GROUPEFFECTOR.html"
  - title: "Cinema 4D 2026 · Time"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OETIME.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 按克隆索引使用步幅、公式与时间效果器

分别按克隆次序、表达式或经过的秒数驱动同一变换。

- 选生成器，执行**运动图形 → 效果器 → 步幅**。在参数页开启一个通道，用**样条**将首尾克隆之间的次序映射到效果范围。

- 增加**步幅间隙**可让若干克隆共用相同变换。即使空间位置差别很小，重排来源或改变数量也会重新分配梯度。

![步幅 (首个 → 末个) · 公式 (sin(id × 0.5 + t)) · 时间 (90° × 2 秒 = 180°)](./assets/controls.svg)

- **公式**中 id 从 0 起，count 为总数，t 为项目时间。可输入 `sin(id*0.5+t)`。id 系数决定相位间隔，t 系数决定速度。

- 匀速运动用**时间**。强度满值时，水平旋转参数设 90° 即每秒增加 90°。静态域权重减半，速率也减半。
