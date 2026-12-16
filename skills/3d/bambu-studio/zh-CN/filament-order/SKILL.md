---
name: bambu-studio-filament-order
title: "分层指定耗材打印顺序"
description: "指定首层耗材优先级，在后续层区间调整颜色顺序。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["盘边齿轮", "盘参数设置", "首层耗材打印顺序", "自动", "自定义", "其他层的耗材打印顺序"]
sources:
  - title: "Bambu Lab Wiki · 设置不同层耗材打印顺序"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/parameter/filament-sequence-for-different-layers"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 分层指定耗材打印顺序

**准备 → 盘边齿轮 → 盘参数设置 → 首层耗材打印顺序**。此项针对同一盘内已分配给模型的颜色。

- 从**自动**切换到**自定义**，按打印顺序拖动色块。关键首层轮廓需要先落料时可将对应耗材移到首位。

- 打开**其他层的耗材打印顺序**设置后续区间。输入起止层，再排列该区间色块。

![首层 · 先 A 后 B / 第 2–8 层 · 先 B 后 A](./assets/controls.svg)

- 未覆盖的层沿用自动策略。某层未出现的耗材没有路径可排，要改覆盖范围可用涂色。

- 在**预览 → 耗材丝**拖底部滑块查看区间首尾层，与自动方案比较换料次数和冲刷量。
