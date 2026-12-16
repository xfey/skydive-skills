---
name: inkscape-live-boolean
title: "链接运算路径的布尔运算"
description: "在可编辑路径之间维持实时并集、交集或差集。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["布尔运算", "BoolOps", "运算路径", "交换运算"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-bool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-bool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 链接运算路径的布尔运算

在可编辑路径之间维持实时并集、交集或差集。

1. 复制第二条路径。在接收路径上从**路径 → 路径效果**添加**布尔运算**，把剪贴板对象链接为**运算路径**。

2. 选择并集、交集、差集或对称差集。关联路径的几何形状驱动结果，运算对象隐藏时仍有效。

![链接运算路径的布尔运算 · 关联对象 · 交集 · 差集](./assets/controls.svg)

3. 做减法时切换**交换运算**可反转被减去的区域。此效果的次序不单由堆叠决定。

4. 内嵌子路径产生意外孔洞时调整输入填充规则。修改关联路径即可重新计算，无需重建运算。
