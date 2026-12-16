---
name: bambu-studio-arrange
title: "自动摆放范围、间距与旋转"
description: "整理单盘或重新分配未锁定的对象，控制间距。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["全局整理", "Shift+A", "单盘整理", "自动摆放选项", "间距", "自动旋转以优化自动摆放效果"]
sources:
  - title: "Bambu Lab Wiki · 自动摆盘功能"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/auto-arranging"
  - title: "BambuStudio · GLCanvas3D.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/GLCanvas3D.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 自动摆放范围、间距与旋转

**准备 → 全局整理**（macOS、Windows 和 Linux 均为 **A**）重新排列未锁定盘，可能按结果增减盘数。

- 按 **Shift+A** 执行**单盘整理**，也可点盘边的整理图标。装不下的对象可能移到盘外。

- 从工具栏展开**自动摆放选项**。**间距**以毫米设置底面间隔，填 0 表示自动计算。

![Shift+A · 单盘 / A · 所有未锁盘](./assets/controls.svg)

- **自动旋转以优化自动摆放效果**允许在盘面内旋转。接缝或外观面需要朝向固定方向时关闭。

- 先定朝向再摆放。更换底面会同时改变排布和 Brim、支撑所需空间。
