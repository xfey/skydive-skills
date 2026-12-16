---
name: bambu-studio-cut-connectors
title: "插销、销钉与按扣配合"
description: "布置连接孔，分别调节侧向余量与插入深度。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["剪切", "平面", "添加连接件", "切割为零件", "插销", "销钉"]
sources:
  - title: "Bambu Lab Wiki · 切割工具"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/cut-tool"
  - title: "BambuStudio · GLGizmoAdvancedCut.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Gizmos/GLGizmoAdvancedCut.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 插销、销钉与按扣配合

**准备 → 剪切**（**C**）→ **平面 → 添加连接件**。先定位切割面。连接件需要独立对象，关闭**切割为零件**。

- **插销**在一侧生成凸柱，另一侧开槽。**销钉**生成两侧孔和独立销。**按扣**带卡接结构。

- 点击切面轮廓内侧，拖标记远离薄边，使连接件全深度都容于两半中。间隔布置两处可限制转动。

![插销 · 一体 / 销钉 · 独立](./assets/controls.svg)

- 用**大小**、**深度**旁的**容差**调整配合。侧壁过紧增加横向余量，顶到底则增加深度余量。点击**确认**。

- 点**执行切割**。使用销钉时，摆放前找到独立销。逐层查看安装孔，确认孔底没有穿破侧壁。
