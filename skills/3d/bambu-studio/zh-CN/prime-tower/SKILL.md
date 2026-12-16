---
name: bambu-studio-prime-tower
title: "擦料塔宽度、斜肋与材料清理量"
description: "预留擦料塔空间，区分恢复挤出和颜色冲刷。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["其他", "擦料塔", "开启", "斜肋外墙", "宽度", "斜肋额外的长度"]
sources:
  - title: "Bambu Lab Wiki · 擦料塔介绍"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/prime-tower"
  - title: "BambuStudio · Tab.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/Tab.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 擦料塔宽度、斜肋与材料清理量

**准备 → 工艺 → 其他 → 擦料塔 → 开启**。换料或平滑延时摄影时可能生成塔，用于返回模型前恢复稳定挤出。

- 在准备页拖塔的占位框，避开模型、Brim 和禁用区。实际范围取决于任务，移动后重新切片。

- 关闭**斜肋外墙**可调传统塔的**宽度**。启用斜肋时 Studio 保持方形占地并自动控制宽度。

![宽度可调 / 斜肋外墙 · 固定宽度](./assets/controls.svg)

- **斜肋额外的长度**延长稳定塔身的肋条。**Brim宽度**改变底部接触。修改后查看附近首层路径。

- Studio 2.x 在支持的耗材预设中调**耗材丝 → 基础信息 → 材料清理量**，控制每次换料在塔上的用量。清除残色的量另由冲刷矩阵控制。
