---
name: bambu-studio-skirt-raft
title: "Skirt 圈数与筏层分离"
description: "区分外围独立引料线与模型下方的承托底座。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["其他", "Skirt圈数", "Skirt距离", "Skirt高度", "支撑", "筏层"]
sources:
  - title: "Bambu Lab Wiki · 支撑耗材与支撑功能的介绍"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/support"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# Skirt 圈数与筏层分离

**准备 → 工艺 → 其他 → Skirt圈数**在首层外围加线，填 0 关闭。独立走线可在模型开始前观察挤出。

- **Skirt距离**控制与模型或 Brim 的间隔。**Skirt高度**使其延续多层。分离的外围线很难固定翘角。

- 需要底座时选**工艺 → 支撑**页的**筏层**组。层数大于 0 会抬起模型，在底面下打印承托层。

![Skirt · 俯视 / 筏层 · 剖面](./assets/controls.svg)

- **筏层扩展**增大底座范围。**筏层Z间距**控制上方分离距离。太小可能粘住模型底面。

- 在**预览**从最底层往上找到模型首层。规划按层事件或比较时间与用料时要计入筏层。
