---
name: cinema-4d-snap-workplane
title: "捕捉、量化变换与工作平面"
description: "捕捉决定落点，量化决定变换步长，工作平面决定倾斜表面上的建模基准。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["顶点捕捉", "量化", "工作平面"]
sources:
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Cinema 4D 2026 · Modeling Settings · Snap"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DMODELING-SNAP_SETTINGS.html"
  - title: "Cinema 4D 2026 · Modeling Settings · Quantize"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DMODELING-QUANTIZE_SETTINGS.html"
  - title: "Cinema 4D 2026 · Workplanes"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/51893.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 捕捉、量化变换与工作平面

捕捉决定落点，量化决定变换步长，工作平面决定倾斜表面上的建模基准。

- 按 **⇧M** 打开建模设置，**⇧S** 切换捕捉。只开启顶点、边中点等所需目标，减少捕捉半径内的冲突。

- **2D** 只对齐投影并保留深度，**3D** 则移到空间目标。启用工具特别捕捉可为当前工具单独保存目标设置。

![顶点捕捉 (3D) · 量化 (15° × 4 = 60°) · 工作平面 (⇧X)](./assets/controls.svg)

- **⇧Q** 切换量化。移动用场景单位，缩放用百分比，旋转用角度。步长 15° 时，六步转过 90°。

- 选面后执行 **⇧C → 对齐工作平面到选集**，用 **⇧X** 锁定。反向命令**对齐选集到工作平面**会移动组件。
