---
name: kicad-multi-unit-symbols
title: "多单元符号与同步引脚编辑"
description: "区分封装单元、共用图形与替代表示形式。"
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: zh-CN
os: [macos, windows, linux]
tags: ["符号编辑器", "多单元符号", "同步引脚编辑模式", "德摩根", "单元"]
sources:
  - title: "KiCad 9.0 · 原理图编辑器 · 符号单元与替代主体样式"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#symbol-units-and-body-styles"
  - title: "KiCad 9.0 · 原理图编辑器 · 为多个单元和备用主体样式定义引脚"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#synchronized-pin-edit-mode"
  - title: "KiCad 9.0 · 原理图编辑器 · 编辑符号属性"
    url: "https://docs.kicad.org/9.0/zh/eeschema/eeschema.html#symbol-properties"
---

# 多单元符号与同步引脚编辑

在符号编辑器的**符号属性**设置单元数量。用顶部单元选择器逐个编辑。

- 重复功能可设为**单元之间可以互换**。各单元功能或引脚布局不同时取消勾选。

- **同步引脚编辑模式**可同步修改对应引脚。各单元填写实际封装编号。添加某个单元专用的引脚前关闭同步。

![单元 A 与 B、同步引脚、共用封装](./assets/controls.svg)

- **所有单元共用**可让各单元显示相同图形或共用引脚。只有同一物理端子才应共用引脚编号。

- **替代主体样式**为同一单元增加另一种画法，保留物理封装和引脚映射。
