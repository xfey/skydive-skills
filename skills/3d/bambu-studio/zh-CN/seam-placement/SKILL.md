---
name: bambu-studio-seam-placement
title: "接缝位置与 Z 缝绘制"
description: "用自动选点、指定区域与屏蔽区控制各层起点。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["质量", "接缝", "接缝位置", "对齐", "最近", "背面"]
sources:
  - title: "Bambu Lab Wiki · 接缝设置"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/Seam"
  - title: "BambuStudio · GLGizmoSeam.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoSeam.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 接缝位置与 Z 缝绘制

**准备 → 工艺 → 质量 → 接缝 → 接缝位置**控制闭合轮廓起止处。**对齐**优先选靠近前一层接缝的候选点。

- **最近**从合适角点中优先选择移动较短的位置。**背面**偏向打印板后侧，旋转模型会改变接缝所在面。

- **随机**分散各层起点。长竖线变成散点，在光滑墙面仍可能可见。

![对齐 / 随机](./assets/controls.svg)

- 选对象 → **Z缝绘制**（三平台 **P**）。左键**添加Z缝**，右键**屏蔽Z缝**，**Shift + 左键**擦除标记。

- **圆**只画可见面片，**球**还会覆盖范围内的隐藏面。画一条贯穿目标层的窄竖带。重新切片后启用**预览 → 缝**查看实际起点。
