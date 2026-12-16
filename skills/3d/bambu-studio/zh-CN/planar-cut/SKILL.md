---
name: bambu-studio-planar-cut
title: "平面剪切与切后朝向"
description: "定位切割面、选择保留侧，决定独立落盘还是保留零件位置。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["剪切", "模式", "平面", "高度", "移动", "Shift"]
sources:
  - title: "Bambu Lab Wiki · 切割工具"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/cut-tool"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 平面剪切与切后朝向

**准备 → 剪切 → 模式 → 平面**（三平台均为 **C**）。拖平面或输入**高度**设水平切面的绝对 Z 值。**移动**为相对偏移，每次调整后归零。

- 拖旋转柄倾斜。按住 **Shift** 用左键拖线，切割面垂直于屏幕。

- 在**切割后**分别勾选 A、B。切出多个碎块时，右键点碎块可将其分到另一组。

![切割平面 / 切割面放置到热床](./assets/controls.svg)

- 要独立对象就取消**切割为零件**。两侧分别选**保持方向**或**切割面放置到热床**决定接触面。

- 勾选**切割为零件**可让两区在同一父对象内对齐，便于分配不同耗材。点**执行切割**生成结果。
