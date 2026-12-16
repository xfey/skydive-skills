---
name: bambu-studio-split-merge
title: "拆分壳体与组合对象"
description: "保留多零件配准用于涂色，或拆开壳体独立摆放。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["拆分为对象", "拆分为零件", "对象", "剪切", "组合", "合并为单个零件"]
sources:
  - title: "Bambu Lab Wiki · 拆分为对象/零件"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/split-to-objects-parts"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 拆分壳体与组合对象

**准备 → 拆分为对象**将不连通的壳体分成独立条目。各对象分别落到打印板，也可跨盘移动。

- **拆分为零件**保留同一父对象和原有偏移。在**对象**中展开，逐个选择区域分配耗材。

- 连续实体没有可拆的壳体边界。用**剪切**（三平台 **C**）新增分界面。

![拆分为对象 / 拆分为零件](./assets/controls.svg)

- 多选对象，右键选**组合**，按当前位置归入同一父对象。子零件可以高于 Z 零点。

- 移父对象保持对齐，选子零件单独编辑。**合并为单个零件**后无法再分别选取。
