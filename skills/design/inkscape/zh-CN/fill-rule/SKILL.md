---
name: inkscape-fill-rule
title: "奇偶与非零填充规则"
description: "通过填充规则控制内嵌或自交子路径的孔洞，无需切割。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["填充规则", "奇偶", "非零", "反向"]
sources:
  - title: "Inkscape · 入门指南 · The Fill and Stroke Dialog"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/fill-and-stroke-dialog.html"
  - title: "Inkscape · 1.4.2 源码 · fill-style.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/fill-style.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 奇偶与非零填充规则

通过填充规则控制内嵌或自交子路径的孔洞，无需切割。

1. 对需要共用填充的独立闭合轮廓执行**路径 → 合并**（**⌘K**，**Ctrl+K**）。独立对象各自计算内部区域。

2. 打开**对象 → 填充与描边 → 填充**。奇偶规则从外部发出射线，跨越边界次数为奇数处填充。

![奇偶与非零填充规则 · 嵌套轮廓 · 奇偶规则 · 非零同向](./assets/controls.svg)

3. 非零规则按方向累计交点。同向嵌套保持实心，反向嵌套互相抵消形成孔洞。

4. 用 **N** 仅选内圈节点，按 **Shift+R** 反转该子路径。若同时反转两圈，相对方向不变。
