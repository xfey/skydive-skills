---
name: cinema-4d-redshift-ocio
title: "OCIO、ACEScg 与线性 EXR 交接"
description: "区分纹理输入解释、线性着色和观看渲染结果时的显示变换。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["OCIO", "ACEScg", "Redshift", "输入", "渲染空间", "视图"]
sources:
  - title: "Cinema 4D 2026 · OCIO Color Management Basics"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/OCIO_OVERVIEW_PAGE.html"
  - title: "Redshift · Color Management - OCIO ACES"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Color+Management+-+OCIO+ACES.html"
  - title: "Redshift · Texture Sampler"
    url: "https://help.maxon.net/r3d/cinema/en-us/Content/html/Texture+Sampler.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# OCIO、ACEScg 与线性 EXR 交接

区分纹理输入解释、线性着色和观看渲染结果时的显示变换。

- 按 **⌘D**（Windows **Ctrl+D**）打开**项目设置 → 色彩管理**。用 OpenColorIO 并选择包含 ACEScg 的配置。Redshift 色彩管理使用相同配置与渲染空间。

- 在**纹理 → 色彩空间**对按 sRGB 编码的彩色图指定 sRGB。粗糙度、蒙版、法线和高度用 Raw，让 0.5 保持为 0.5。

![输入 (sRGB · Raw) → 渲染空间 (ACEScg) → 视图 (显示变换)](./assets/controls.svg)

- 按来源原色标记 HDR 照明，常见为场景线性 Rec.709-sRGB。仅凭 EXR 后缀无法判定 ACEScg。在渲染视图选择目标显示设备与视图。

- 合成用 EXR 保持场景线性 ACEScg，不烘焙显示外观。在合成软件按 ACEScg 解释，只应用一次相同视图。深度和 ID 通道按数据处理。
