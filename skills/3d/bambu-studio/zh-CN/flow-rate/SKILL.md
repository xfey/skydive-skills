---
name: bambu-studio-flow-rate
title: "流量比例校准与精调"
description: "比较粗调和精调样片顶面，保存校准后的耗材预设。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["校准", "流量比例", "手动校准", "完整校准", "校准1", "校准2"]
sources:
  - title: "Bambu Lab Wiki · 流量比例校准"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/calibration_flow_rate"
  - title: "BambuStudio · CalibrationWizardSavePage.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/CalibrationWizardSavePage.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 流量比例校准与精调

**校准 → 流量比例 → 手动校准 → 完整校准**。选喷嘴、打印板与材料。流量比例缩放整个打印过程的稳定挤出量。

- 开始**校准1**。用侧光观察各样片中部。线间空隙表示料少，凸起犁纹表示料多。

- 按正负标号选最平整且无缝的样片。原值 0.95 选 +5% 时得 0.95 × 1.05 = 0.9975。Studio 会计算新比例。

![线间有缝 / 均匀闭合顶面](./assets/controls.svg)

- 继续**校准2**在结果附近细调，或选**跳过校准2**。第二组样片以新结果为基准。

- 命名耗材预设并点**完成**。回准备页选该预设核对**流量比例**。变速时的压力补偿由独立的 K 记录控制。
