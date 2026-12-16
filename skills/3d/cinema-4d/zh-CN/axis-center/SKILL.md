---
name: cinema-4d-axis-center
title: "轴心模式、建模枢轴与轴对齐"
description: "区分修改对象原点、相对原点移动几何体和临时调整建模轴心。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["轴对齐", "模型", "轴对齐到对象", "对象对齐到轴"]
sources:
  - title: "Cinema 4D 2026 · Enable Axis"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/5493.html"
  - title: "Cinema 4D 2026 · Axis Center"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/11100.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 轴心模式、建模枢轴与轴对齐

区分修改对象原点、相对原点移动几何体和临时调整建模轴心。

- 在模型或对象模式按 **L** 启用轴心。对可编辑网格用 **E** 移动、**R** 旋转轴心。变换对象前再次按 **L** 退出。

- 在点、边、面模式，**L** 调整当前选集的建模轴心。改变选集后枢轴可能重新计算。

![模型 (中心) · 轴对齐到对象 (几何体不动) · 对象对齐到轴 (轴心不动)](./assets/controls.svg)

- 精确定位用 **⇧C → 轴对齐 → 中心**。选**轴对齐到对象**保留顶点世界位置，选**对象对齐到轴**则移动网格。

- 关闭**点中心**后按包围盒百分比定位。X、Z 取 0%，Y 取 −100%，轴心落在当前坐标系的底面中心。计入子级可按整个分支计算。
