---
name: cinema-4d-instance-modes
title: "实例、渲染实例与多重实例"
description: "根据副本是否需要独立变形、多少对象数据可以共享来选择实例模式。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["实例", "渲染实例", "多重实例"]
sources:
  - title: "Cinema 4D 2026 · Instance Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OINSTANCE-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Cloner Object · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OMOGRAPH_CLONER-ID_OBJECTPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 实例、渲染实例与多重实例

根据副本是否需要独立变形、多少对象数据可以共享来选择实例模式。

- 在**实例 → 对象**把源对象拖入参考对象。克隆对象则用**对象 → 实例模式**。修改源参数可更新副本几何体。

- 副本需要独立变形时选**实例**。每份都能单独修改，也可能分别占用计算后的几何数据。

![实例 (独立变形) · 渲染实例 (共享网格) · 多重实例 (批量变换)](./assets/controls.svg)

- **渲染实例**在渲染时共享源几何。各副本可分别位移、缩放、旋转。需要统一变形时修改源对象，副本无法分别变形。

- **多重实例**按源批量处理变换。实例对象可用矩阵提供位置，密集克隆可降低视窗显示精度。需要不受支持的单体动力学时换回其他模式。
