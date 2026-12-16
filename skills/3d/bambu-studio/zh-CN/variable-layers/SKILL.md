---
name: bambu-studio-variable-layers
title: "自适应层高与 Z 曲线编辑"
description: "将薄层集中在斜面，按高度刷选并平滑过渡。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["可变层高", "细节/速度", "自适应", "Shift + 左键", "Shift + 右键", "半径"]
sources:
  - title: "Bambu Lab Wiki · 可变层高"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/adaptive-layer-height"
  - title: "BambuStudio · GLCanvas3D.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/GLCanvas3D.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 自适应层高与 Z 曲线编辑

选模型，打开**准备 → 可变层高**。右侧竖条沿模型 Z 排列，每个高度位置记录局部层厚。

- 将**细节/速度**偏向细节，点**自适应**。陡直墙面通常比平缓斜面更能接受厚层。

- 在竖条上左键刷可减小层高，右键刷可增大层高。局部修正时只刷一小段高度。

![自适应分层 / 平滑后的曲线](./assets/controls.svg)

- **Shift + 左键**恢复该段基础层高，**Shift + 右键**局部平滑。设**半径**并点**平滑模式**做整体平滑，选**保留最小**保护精细区域。

- 切片后在**预览**读连续层的 Z 值。若擦料塔需要同步层高或有机树支撑冲突，可恢复固定层高或调整冲突选项。
