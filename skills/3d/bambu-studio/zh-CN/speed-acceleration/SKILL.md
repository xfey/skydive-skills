---
name: bambu-studio-speed-acceleration
title: "分区速度与加速度限制"
description: "设置墙与空驶目标速度，理解短线段的速度限制。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["速度", "其他层速度", "首层速度", "外墙", "内墙", "顶面"]
sources:
  - title: "Bambu Lab Wiki · 切片参数设置指南"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/how-to-set-slicing-parameters"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 分区速度与加速度限制

**准备 → 工艺 → 速度 → 其他层速度**按特征设 mm/s 速度。**首层速度**独立控制贴板阶段。

- 可降低**外墙**速度改善外观，同时保持较快**内墙**。**顶面**和**稀疏填充**各有独立目标。

- **空驶速度**控制不挤出的移动。在**加速度**中按 mm/s² 设**普通打印**及各项覆盖值。降低外墙加速度可缓和急转。

![长线段 · 匀速 / 短线段 · 峰值](./assets/controls.svg)

- 从静止以 2,000 mm/s² 加速到 200 mm/s 需要 10 mm，尚未计减速距离。短线段可能达不到目标值。

- 用**预览 → 速度**看切片目标。冷却、最大体积速度和机器运动限制都会降低实际速度。
