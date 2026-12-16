---
name: bambu-studio-flow-dynamics
title: "动态流量与压力提前系数 K"
description: "按线宽变化或转角选择 K 值，关联对应耗材。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["校准", "动态流量", "手动校准", "图案", "起始k值", "结束k值"]
sources:
  - title: "Bambu Lab Wiki · 动态流量校准"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/calibration_pa"
  - title: "BambuStudio · CalibrationWizardPresetPage.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/CalibrationWizardPresetPage.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 动态流量与压力提前系数 K

**校准 → 动态流量 → 手动校准**。选已连接的打印机、喷嘴、打印板及耗材。K 补偿加减速时的压力变化。

- 用**图案**看转角，或用**线**看线宽变化。设置**起始k值**、**结束k值**和**值步长**。小范围细调可用 0.002 步长。

- 点**校准**发送测试。按实物标号选既不堆料也不变细的转角，或变速前后宽度最均匀的线。

![转角堆料 / 均匀过渡](./assets/controls.svg)

- 输入**系数K**，命名记录并点**完成**。在**设备**打开对应料槽，支持时选已保存的压力提前配置。

- **自动校准**取决于机型与喷嘴。打印前自动校准可能覆盖本次任务的已存 K 值。比较保存值时使用手动模式。
