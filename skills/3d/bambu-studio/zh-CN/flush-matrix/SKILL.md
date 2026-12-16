---
name: bambu-studio-flush-matrix
title: "换色冲刷矩阵与乘数"
description: "按换出与换入方向读取每组数据，缩放计算出的冲刷量。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["耗材丝", "冲刷体积", "重新计算", "自动计算冲刷体积", "乘数", "冲刷"]
sources:
  - title: "Bambu Lab Wiki · 减少多色打印时的材料浪费"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/reduce-wasting-during-filament-change"
  - title: "BambuStudio · WipeTowerDialog.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/WipeTowerDialog.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 换色冲刷矩阵与乘数

**准备 → 耗材丝 → 冲刷体积**打开多耗材项目的矩阵。先设实际料卷颜色和材料预设再计算。

- 以**从**对应的换出行为起点，查**到**对应的换入列，单位 mm³。反向换色看另一格。同材质黑换白通常需更多冲刷。

- 点**重新计算**自动估算。偏好设置中**自动计算冲刷体积**可能在修改颜色后覆盖手动值。

![深色 → 浅色 / 浅色 → 深色](./assets/controls.svg)

- **乘数**缩放表内数值。400 mm³ 乘 0.8 得 320 mm³，实际还受机型限制。仅单向串色时单独调该格。

- 重新切片对照**冲刷**与换料次数。异种材料之间应留余量，即使看不出混色，残料也可能减弱层间结合。
