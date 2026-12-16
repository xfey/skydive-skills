---
name: bambu-studio-xy-compensation
title: "内外轮廓尺寸与象脚补偿"
description: "分别校正测得的径向误差和首层外扩。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["质量", "精度", "X-Y 内轮廓尺寸补偿", "X-Y 外轮廓尺寸补偿", "象脚补偿", "预览"]
sources:
  - title: "Bambu Lab Wiki · X-Y 内/外轮廓尺寸补偿"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/xy-hole-contour-compensation"
  - title: "Bambu Lab Wiki · 象脚补偿"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/elephant-foot"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 内外轮廓尺寸与象脚补偿

**准备 → 工艺 → 质量 → 精度**。在首层上方测孔和外形尺寸，区分整体误差与底部外扩。

- **X-Y 内轮廓尺寸补偿**正值扩大内孔。竖孔实测 9.8 mm、目标 10.0 mm，可试 (10.0 − 9.8) ÷ 2 = +0.10 mm。

- **X-Y 外轮廓尺寸补偿**正值扩大外形。宽度大 0.2 mm 时可试每侧 −0.10 mm。这些偏移不缩放 Z。

![扩大内孔 / 首层内缩](./assets/controls.svg)

- 只有底部外扩时用**象脚补偿**内缩首层。过大会消去狭窄接触区。

- 在**预览**对比首层与后续轮廓，冷却后复测成品。横孔还会受悬垂下坠和层高影响。
