---
name: bambu-studio-shells
title: "墙层数与实心壳体厚度"
description: "控制侧壁圈数并保留顶底最小实心厚度。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["强度", "墙层数", "顶部/底部外壳", "顶部壳体层数", "底部壳体层数", "顶部壳体厚度"]
sources:
  - title: "Bambu Lab Wiki · 强度高级设置"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/strength-advance-settings"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 墙层数与实心壳体厚度

**准备 → 工艺 → 强度 → 墙 → 墙层数**指定轮廓圈数。增加圈数可加强侧壁，也会挤占内部填充空间。

- 三道 0.42 mm 线粗估墙厚 1.26 mm。实际受搭接、变线宽与薄壁几何影响。

- 打开**顶部/底部外壳**。**顶部壳体层数**负责封住稀疏填充，**底部壳体层数**决定实心底板，两者分别设置。

![墙层数 · 俯视 / 顶底壳体 · 剖面](./assets/controls.svg)

- 0.20 mm 等高层打四层为 0.80 mm。更大的**顶部壳体厚度**下限会要求增加层数，尤其是细层区。

- 切片后从顶面逐层下移至出现稀疏填充。顶面下陷时可比较加厚实心层与缩短下方填充跨距的效果。
