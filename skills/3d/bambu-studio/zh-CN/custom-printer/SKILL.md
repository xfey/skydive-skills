---
name: bambu-studio-custom-printer
title: "自定义打印机与喷嘴预设"
description: "定义可打印范围，生成匹配的材料及工艺选项。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["打印机", "创建打印机", "选择/移除打印机（系统预设）", "为现有打印机创建喷嘴", "喷嘴直径", "可打印形状"]
sources:
  - title: "Bambu Lab Wiki · 创建自定义打印机或喷嘴"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/3rd-party-printer-profile"
  - title: "BambuStudio · PresetComboBoxes.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/PresetComboBoxes.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 自定义打印机与喷嘴预设

**准备 → 打印机 → 创建打印机**打开自定义向导。已列出的机型可在**选择/移除打印机（系统预设）**启用官方配置。

- 新机型选**创建打印机**，已有自定义机型增加口径则选**为现有打印机创建喷嘴**。

- 选厂商、机型和**喷嘴直径**。用毫米填**可打印形状**、**原点**和**最大打印高度**。热床贴图只改变外观参照。

![打印板 · XY 原点 / 高度 · Z 上限](./assets/controls.svg)

- 选兼容的**打印机预设**继承机器参数。用**基于当前打印机创建**或模板提供耗材与工艺预设。

- 在准备页选新打印机。导出前核对尺寸、运动限制和机器 G-code，复制来的设置沿用源机型参数。
