---
name: bambu-studio-dovetail
title: "燕尾榫凹槽与滑入间隙"
description: "设置咬合切面，在榫槽周围保留足够的实体厚度。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["剪切", "模式", "燕尾榫", "凹槽", "宽度", "深度"]
sources:
  - title: "Bambu Lab Wiki · 切割工具"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/cut-tool"
  - title: "BambuStudio · GLGizmoAdvancedCut.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoAdvancedCut.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 燕尾榫凹槽与滑入间隙

**准备 → 剪切**（三平台 **C**）→ **模式 → 燕尾榫**。移动并旋转切面，让榫穿过实体，并为滑入方向留出空间。

- 在**凹槽**中，**宽度**设切面处的榫根宽度，**深度**设嵌入量。加深时留意榫槽背后仍需有足够壁厚。

- **翼偏角**控制榫头外展，**凹槽角**调整接收侧的内收形状。主体有锥度时对比两端截面。

![外展榫头 / 配合凹槽](./assets/controls.svg)

- 用宽度旁的**容差**预留侧向滑动间隙，用深度容差避免顶底。侧隙过大，完全插入后仍会横向晃动。

- 保留两侧，点**执行切割**。若出现非流形警告，修复对应半件，在**预览**检查榫口最窄处。
