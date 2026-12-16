---
name: audacity-spectral-edit
title: "频谱选区、陷波与搁架滤波"
description: "框选时频区域，根据频率边界的数量与位置选择滤波方式。"
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: zh-CN
os: [macos, windows, linux]
tags: ["频谱选区", "频谱删除", "频谱编辑多功能工具", "频谱编辑参量 EQ", "频谱编辑搁架"]
sources:
  - title: "Audacity Manual · Spectral Selection and Editing"
    url: "https://manual.audacityteam.org/man/spectral_selection.html"
  - title: "Audacity Manual · Spectral Selection Toolbar"
    url: "https://manual.audacityteam.org/man/spectral_selection_toolbar.html"
  - title: "Audacity Manual · Spectral Edit Multi Tool"
    url: "https://manual.audacityteam.org/man/spectral_edit_multi_tool.html"
  - title: "Audacity Manual · Spectral Edit Parametric EQ"
    url: "https://manual.audacityteam.org/man/spectral_edit_parametric_eq.html"
  - title: "Audacity Manual · Spectral Edit Shelves"
    url: "https://manual.audacityteam.org/man/spectral_edit_shelves.html"
  - title: "Audacity Manual · Spectral Delete"
    url: "https://manual.audacityteam.org/man/spectral_delete.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# 频谱选区、陷波与搁架滤波

矩形可同时限制时间和频率。普通剪切或删除仍作用于整个频带。

1. 在轨道菜单选 `频谱图`，在 `频谱图设置` 启用频谱选区。横拖定时长，纵拖定带宽。按住 Shift 拖动上下边界之一，可固定另一边。

2. 打开 `视图 > 工具栏 > 频谱选择工具栏`。用 `高低频率` 框住单音，如 59–61 Hz。中心频率为两端的几何平均值。

3. 在 `效果器 > 频谱工具` 中，`频谱编辑多功能工具` 对双边选区实施陷波。向下延至 0 Hz 变为高通，向上延至奈奎斯特频率变为低通。

![时间 × 频率 59–61 Hz，双边界 陷波，低端开放 高通](./assets/diagram.svg)

4. 仅需衰减时，设两个有限边界，用 `频谱编辑参量 EQ` 并将 `增益（dB）` 设为负值。`频谱编辑搁架` 在一端开放时生成低频或高频搁架。

5. `频谱删除` 移除该频带。在 44.1 kHz 下，若下界低于约 100 Hz，可能连上界以下的全部频率都被移除。电源嗡声宜用陷波，各次谐波分别选择。
