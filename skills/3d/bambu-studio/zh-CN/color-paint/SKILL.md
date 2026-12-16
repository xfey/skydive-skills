---
name: bambu-studio-color-paint
title: "涂色画笔、面片与边沿检测"
description: "绘制可见或隐藏面片，填充连通面并清理缝隙。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["涂色", "1–9", "三角形", "填充", "边沿检测", "智能填充角度"]
sources:
  - title: "Bambu Lab Wiki · 涂色工具使用指南"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/color-painting-tool"
  - title: "BambuStudio · GLGizmoMmuSegmentation.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoMmuSegmentation.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 涂色画笔、面片与边沿检测

在**准备**添加项目耗材，选一个对象 → **涂色**（三平台 **N**）。按 **1–9** 选耗材，左键拖动绘制。

- **圆**画可见面片，**球**覆盖笔刷体积内的所有面，**三角形**逐片选择，适合修边。

- **填充**沿同色连通面扩展。开启**边沿检测**并降低**智能填充角度**，让填充在较缓的折角停下。

![三角形 / 填充 · 边沿检测](./assets/controls.svg)

- **高度范围**对同一 Z 区间内不连通的面也生效。设底部与高度后旋转检查背面。

- **Shift + 左键**擦除绘制。用**缝隙填充**清理小孤区。重新切片，在**预览 → 耗材丝**检查细条是否因线宽消失。
