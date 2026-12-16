---
name: bambu-studio-support-filament
title: "专用支撑界面耗材"
description: "仅为接触层分配易分离材料，设置零间隙支撑。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["支撑", "支撑耗材", "支撑/筏层主体", "支撑/筏层界面", "Support for PLA", "顶部Z距离"]
sources:
  - title: "Bambu Lab Wiki · 支撑耗材与支撑功能的介绍"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/support"
  - title: "Bambu Lab Wiki · PLA Basic 与 PETG HF、PETG Basic 互相支撑打印指南"
    url: "https://wiki.bambulab.com/zh/filament-acc/filament/h2d-pla-and-petg-mutual-support"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 专用支撑界面耗材

**准备 → 工艺 → 支撑 → 支撑耗材**。将模型材料及兼容的界面材料加入项目，开启支撑。

- **支撑/筏层主体**沿用模型材料，**支撑/筏层界面**分配第二种耗材。这样只在接触层换料。

- PLA 可匹配 **Support for PLA** 预设。适配方案中 PLA Basic 与 PETG 结合较弱，可互作界面材料。

![同料 · 留间隙 / 易分离界面 · 0 mm](./assets/controls.svg)

- 已验证易分离的组合可接受建议值，或把**顶部Z距离**设为 **0 mm** 并保留非零**顶部接触面层数**。普通同料支撑仍要留间隙。

- 在**预览 → 耗材丝**确认接触层连续。共用喷嘴时双向充分冲刷，避免界面料残留在承力层。
