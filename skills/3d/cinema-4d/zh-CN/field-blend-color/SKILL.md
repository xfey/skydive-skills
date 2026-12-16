---
name: cinema-4d-field-blend-color
title: "域混合、组域与颜色重映射"
description: "分别合成数值影响与颜色，再把结果共享给多个效果器。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["域", "正片叠底", "颜色重映射"]
sources:
  - title: "Cinema 4D 2026 · Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/58091.html"
  - title: "Cinema 4D 2026 · Layer Controls · Blending"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLBASE-ID_FIELDLAYER_BASICGROUP.html"
  - title: "Cinema 4D 2026 · Group Field"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FGROUP.html"
  - title: "Cinema 4D 2026 · Linear Field · Color Remap"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/FLINEAR-FIELD_GROUP_COLOR.html"
  - title: "Cinema 4D 2026 · Plain · Parameter"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OEPLAIN-ID_MG_BASEEFFECTOR_GROUPPARAMETER.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 域混合、组域与颜色重映射

分别合成数值影响与颜色，再把结果共享给多个效果器。

- 在**效果器 → 域**把基础域放底层，蒙版放上方。开启数值通道，在满强度下选**正片叠底**保留交叠范围。

- 输入 0.8 和 0.5 时，正片叠底得 0.4，最大得 0.8，添加在限制前为 1.3。降低上层可见度可混回底层结果。

![域 (从下到上) → 正片叠底 (0.8 × 0.5 = 0.4) → 颜色重映射 (渐变)](./assets/controls.svg)

- 在域的**颜色重映射**中选渐变，沿数值范围放置色标。开启颜色通道，在简易效果器选**参数 → 颜色模式 → 域颜色**。

- 把这些层放进**组域**，将组域对象拖到其他列表。各列表仍能把共享结果与自身的局部蒙版混合。
