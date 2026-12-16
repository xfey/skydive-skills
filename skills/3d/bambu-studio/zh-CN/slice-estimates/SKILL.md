---
name: bambu-studio-slice-estimates
title: "分盘时间与耗材估算"
description: "比较路径成本并分开核算模型、冲刷与擦料塔用料。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["切片单盘", "预览", "切片结果", "走线类型", "冲刷", "擦料塔"]
sources:
  - title: "Bambu Lab Wiki · 查看切片信息"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/view-slicing-information"
  - title: "Bambu Lab Wiki · 减少多色打印时的材料浪费"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/reduce-wasting-during-filament-change"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 分盘时间与耗材估算

**切片单盘 → 预览 → 切片结果**。展开估算，比较时保持打印机、盘及耗材组合一致。

- 在**走线类型**比较墙、实心面、支撑和填充的时间与占比。耗时大项的小幅变化也可能主导总节省量。

- 逐种读耗材长度和重量。多色任务区分**冲刷**、**擦料塔**与模型用量。按**总计**估计料卷需求。

![模型 + 冲刷 + 擦料塔 / 减少切换后](./assets/controls.svg)

- 对比**模型打印时间**和**总时间**，计入准备与延时摄影。短层反复换料可能占用主要时间。

- 使用**切片所有盘**，有**所有盘切片信息**时汇总查看。排期还要单看每盘总时长，因为每盘都要单独启动。
