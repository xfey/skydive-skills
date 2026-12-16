---
name: bambu-studio-overhang-speed
title: "悬垂分档降速与桥接速度"
description: "读懂料线悬空百分比并单独调节完整跨桥。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["速度", "悬垂降速", "悬垂速度", "0 mm/s", "桥接", "预览"]
sources:
  - title: "Bambu Lab Wiki · 悬垂降速"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/slow-down-for-overhang"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 悬垂分档降速与桥接速度

**准备 → 工艺 → 速度 → 悬垂降速**显示**悬垂速度**各档。百分比表示相对下层悬空的线宽比例。

- 0.4 mm 墙线伸出下层 0.2 mm，约有 50% 悬空。这里描述线宽搭接，与支撑的角度阈值单位不同。

- 搭接越少可设越低的目标。某档填 **0 mm/s** 表示沿用墙速度，不额外降速。

![部分承托 / 两端桥接](./assets/controls.svg)

- 两端有锚点、中间完全悬空时查看**桥接**速度。被判为桥接的路径可能跳过部分悬垂分档。

- 在**预览 → 走线类型**与**速度**对照同一层。若各档速度相近，查看冷却降速与材料体积流量上限。
