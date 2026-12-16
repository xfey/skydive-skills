---
name: bambu-studio-infill-patterns
title: "稀疏填充密度与图案结构"
description: "对比实心顶层下方连续、交叉与分支路径。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["强度", "稀疏填充", "稀疏填充密度", "稀疏填充图案", "直线", "立方体"]
sources:
  - title: "Bambu Lab Wiki · 切片参数表格"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter-table"
  - title: "BambuStudio · PrintConfig.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/libslic3r/PrintConfig.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 稀疏填充密度与图案结构

**准备 → 工艺 → 强度 → 稀疏填充**。提高**稀疏填充密度**可缩短壳内悬空跨距。设为 0% 时顶层可能要跨越整个空腔。

- 在**稀疏填充图案**中，**直线**逐层切换平行线方向，**立方体**构成交错的三维格架。

- **螺旋体**使用随 Z 变化的波状线，同层不自交。**交叉层叠**在连续层间交织路径。

![螺旋体 · 截面 / 闪电 · 顶部支撑](./assets/controls.svg)

- **闪电**向顶层分支，下方保留大块空腔，适用于主要承托顶面、无需均匀内部加强的区域。

- 在**预览 → 走线类型**隐藏外层路径，连续查看数层。相同密度下比较估算时间、重量和第一层实心层的跨距。
