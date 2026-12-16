---
name: bambu-studio-color-schemes
title: "速度、流量与温度颜色方案"
description: "在同一层同一位置对照材料、挤出尺寸与冷却状态。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["预览", "颜色方案", "耗材丝", "速度", "流量", "线宽"]
sources:
  - title: "Bambu Lab Wiki · 查看切片信息"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/view-slicing-information"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 速度、流量与温度颜色方案

**预览 → 颜色方案**改变颜色含义。固定层和视角，每次切换重新读图例，同色可能代表不同物理量。

- **耗材丝**显示项目材料分配。匹配实际 AMS 槽之前，先核对涂色边界与支撑界面。

- **速度**显示运动目标，**流量**显示每秒体积。同速的两条线若**线宽**或**层高**不同，流量也不同。

![速度 · mm/s / 流量 · mm³/s](./assets/controls.svg)

- 在顶部狭窄处对照**层时间**和**风扇速度**。短层可能触发风扇提速或冷却降速。

- **温度**显示计划喷嘴目标，包含首层变化。实际温度要看当前打印机的**设备**读数。
