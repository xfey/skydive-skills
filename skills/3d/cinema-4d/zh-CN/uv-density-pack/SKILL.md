---
name: cinema-4d-uv-density-pack
title: "纹素密度与 UV 打包缩放"
description: "先指定单位表面长度使用的像素数，再决定打包时能否重新缩放区块。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["获取纹素密度", "设置纹素密度", "UV 打包"]
sources:
  - title: "Cinema 4D 2026 · Get Texel Density"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/UV_Get_Texel_Density.html"
  - title: "Cinema 4D 2026 · Set Texel Density (Selected)"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/UV_Set_Texel_Density.html"
  - title: "Cinema 4D 2026 · UV Packing · Options"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLUVPACKING-MDATA_MAINGROUP.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 纹素密度与 UV 打包缩放

先指定单位表面长度使用的像素数，再决定打包时能否重新缩放区块。

- 在 **UV 编辑**的编辑器上方填入目标贴图分辨率。选参考区域并获取纹素密度写入 TD，或直接填写目标密度。

- 选完整区块，执行**设置纹素密度（所选）**。20 cm 的边按每厘米 10 像素需 200 像素，约占 2048 像素宽度的 9.77%。

![获取纹素密度 (参考面) → 设置纹素密度 (每厘米 10 像素) → UV 打包 (间隔 8 像素)](./assets/controls.svg)

- 在 **UV 打包 → 缩放**选保持以保留尺寸，选纹素密度以执行 TD，或选自动+适应填满可用空间。方向性贴图应保持朝向。

- 按输出分辨率设置像素间隔。2048 时的 8 像素缩到 1024 只剩 4 像素。排不下时增加平铺区块或明确降低 TD。
