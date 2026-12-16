---
name: bambu-studio-sequence
title: "逐层、逐件与机头避让"
description: "调整整件打印顺序，判断逐件打印的平面与高度限制。"
app: bambu-studio
app_name: "Bambu Studio"
app_version: "2.x"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["其他", "特殊模式", "打印顺序", "逐层", "逐件", "对象"]
sources:
  - title: "Bambu Lab Wiki · 逐件打印"
    url: "https://wiki.bambulab.com/zh/software/bambu-studio/sequent-print"
  - title: "BambuStudio · 简体中文界面词条"
    url: "https://github.com/bambulab/BambuStudio/blob/master/bbl/i18n/zh_CN/BambuStudio_zh_CN.po"
---

# 逐层、逐件与机头避让

**准备 → 工艺 → 其他 → 特殊模式 → 打印顺序**。**逐层**在各高度遍历所有对象，排列可较密，但增加对象间空驶。

- **逐件**完成一个再开始下一个。可减少跨对象拉丝，以及不同单色对象之间反复换料。

- 在**对象**中拖动条目调整顺序。移动模型显示避让圈，分开重叠区域或重新自动摆放。

![避让区相交 / 分开摆放](./assets/controls.svg)

- 已完成对象也可能碰到滑杆或横梁。检查 Y 范围重合件的高度警告。最高件放最后可为前序运动留空间。

- 检查当前盘的**打印顺序**覆盖值。若碰撞警告仍在，可分盘或改回**逐层**。
