---
name: bambu-studio-mesh-repair
title: "非流形修复与网格简化"
description: "修复开边，减少三角面并保留关键轮廓。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["对象", "修复模型", "简化模型", "细节等级", "简化率", "显示线框"]
sources:
  - title: "Bambu Lab Wiki · 修复模型"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/fix-model"
  - title: "Bambu Lab Wiki · 简化模型"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/simplify-model"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 非流形修复与网格简化

**准备 → 对象**会标出网格异常。点击警告，或在支持时右键选**修复模型**。开边会造成内外判定不清。

- 微软修复途径需要 Windows 10/11。macOS 或 Linux 若无此项，可在源网格编辑器补洞并清理相交壳体后重新导入。

- 三角面过多时右键**简化模型**。按**细节等级**或**简化率**控制，简化率越大删去的面越多。

![开放边界 / 闭合网格](./assets/controls.svg)

- 在曲边和小孔处启用**显示线框**。若选**保留所有绘制**，需查看重新映射的颜色和接缝区域。

- 点**应用**，重新切片并查看修复处截面。即使网格闭合，原本需要的通孔也可能被填上。
