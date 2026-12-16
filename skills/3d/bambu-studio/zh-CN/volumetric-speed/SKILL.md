---
name: bambu-studio-volumetric-speed
title: "最大体积速度与走线限速"
description: "按料线尺寸与材料流量上限估算可达线速度。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["耗材丝", "耗材丝设置", "体积速度限制", "最大体积速度", "mm³/s", "预览"]
sources:
  - title: "Bambu Lab Wiki · 切片参数设置指南"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/how-to-set-slicing-parameters"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · CalibrationWizardPresetPage.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/CalibrationWizardPresetPage.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 最大体积速度与走线限速

**准备 → 耗材丝 → 编辑图标 → 耗材丝设置 → 耗材丝 → 体积速度限制 → 最大体积速度**。这里限制材料吞吐量，单位 **mm³/s**，墙速度单位则为 mm/s。

- 用线宽 × 层高 × 线速度估算每秒体积。矩形近似忽略料线圆边和局部挤出调整。

- 0.45 × 0.20 mm 以 200 mm/s 打印约需 18 mm³/s。上限 12 mm³/s 时，同截面约可达 133 mm/s。

![目标流量 / 限制后流量](./assets/controls.svg)

- 沿长填充线对比**预览 → 流量**和**速度**。流量持平而宽线变慢，可能已触及材料上限。

- 支持时用**校准 → 最大体积速度**做步进测试。按该材料、温度与喷嘴组合，保存低于开始欠挤位置的数值。
