---
name: bambu-studio-skip-objects
title: "打印中跳过失败对象"
description: "按盘面位置跳过指定对象，让其余对象继续打印。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["设备", "设备状态", "当前任务", "零件跳过", "跳过", "继续"]
sources:
  - title: "Bambu Lab Wiki · 远程控制和监控打印机"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/remote-control"
  - title: "BambuStudio · PartSkipDialog.cpp"
    url: "https://github.com/bambulab/BambuStudio/blob/master/src/slic3r/GUI/PartSkipDialog.cpp"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 打印中跳过失败对象

**设备 → 设备状态 → 当前任务 → 零件跳过**打开选择窗口。支持时也可在 Bambu Handy 当前任务中跳过对象。

- 按盘边与相邻轮廓在示意图中定位失败件。多个副本挤在一起时先放大再选。

- 选中受影响对象并核对已选数量。多零件对象可能只有一个可选单元，不能单独跳过子零件。

![选中失败对象 / 其余对象继续](./assets/controls.svg)

- 选**跳过 → 继续**取消这些对象的后续路径。确认后无法撤销，选中全部会停止任务。

- 不可用时检查任务支持情况与对象数据。单盘超过 64 个对象时 Studio 会禁用跳过。若脱落物干扰其余路径，应先暂停。
