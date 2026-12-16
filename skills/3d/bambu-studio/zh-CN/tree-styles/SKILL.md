---
name: bambu-studio-tree-styles
title: "树状支撑样式与分支几何"
description: "比较苗条树、粗壮树、有机树和混合树，调整延伸与刚度。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["支撑", "类型", "树状(自动)", "树状(手动)", "样式", "苗条树"]
sources:
  - title: "Bambu Lab Wiki · 支撑耗材与支撑功能的介绍"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/support"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 树状支撑样式与分支几何

**准备 → 工艺 → 支撑 → 类型 → 树状(自动)**或**树状(手动)**，再选**样式**。指定样式可跨预设比较同一模型。

- **苗条树**分支较轻，便于拆除。**粗壮树**加强高而不稳的分支，耗材也会增加。

- **有机树**采用弯曲分支并积极合并邻近树枝。使用可变层高时可选兼容的**混合树**。

![有机树 · 合并树干 / 混合树 · 平面托底](./assets/controls.svg)

- **混合树**在大块平坦悬空面下使用普通网格，其他区域使用分支。留意曲面交界的网格边缘。

- 在**树状支撑**中增大**分支直径**提高刚度，减小**分支距离**使接触点更密。增大**分支角度**允许更远的横向延伸。
