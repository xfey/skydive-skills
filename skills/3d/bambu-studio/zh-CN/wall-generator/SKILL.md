---
name: bambu-studio-wall-generator
title: "经典与 Arachne 薄壁生成"
description: "比较固定线宽与变线宽在渐窄边缘的路径。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["质量", "墙生成器", "经典", "强度", "检查薄壁", "Arachne"]
sources:
  - title: "Bambu Lab Wiki · 墙生成器介绍"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/wall-generator"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 经典与 Arachne 薄壁生成

**准备 → 工艺 → 质量 → 墙生成器**。开启**高级**查看过渡参数。在相同喷嘴和墙层数下比较两种方案。

- **经典**沿用设定线宽。放不下另一道墙时可能留下间隙、生成填缝或略去过窄区域。

- 经典模式可在**强度**试用**检查薄壁**，让合适的薄壁以单线生成。沿渐窄区域全长检查结果。

![经典 · 固定线宽 / Arachne · 渐变线宽](./assets/controls.svg)

- **Arachne**改变线宽与线数。**最小特征尺寸**筛掉过细特征，**墙最小线宽**限制生成料线的最小宽度。

- 增大**墙过渡长度**让变化分布在更长距离。在**预览 → 走线类型**对比实际轮廓与填缝。
