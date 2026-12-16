---
name: inkscape-layers-stack
title: "图层层级与堆叠顺序"
description: "在父级之间移动对象，并控制可见性、锁定与局部堆叠。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["图层与对象", "堆叠顺序", "可见性", "锁定"]
sources:
  - title: "Inkscape · 入门指南 · Stacking Order"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/stacking-order.html"
  - title: "Inkscape · 1.4.2 源码 · objects.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/objects.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 图层层级与堆叠顺序

在父级之间移动对象，并控制可见性、锁定与局部堆叠。

1. 按 **⇧⌘L**（**Ctrl+Shift+L**）打开**图层 → 图层与对象**，展开行以区分子对象和所在群组或图层。

2. 用行内的眼睛或锁切换状态。隐藏或锁定父级会影响其子项。双击标签设置便于查找的名称。

![图层层级与堆叠顺序 · 父级与子项 · 堆叠顺序 · 移到其他层](./assets/controls.svg)

3. 拖到同级行之间可排序，拖入容器可更换父级。**Shift+Page Up/Down** 将选中对象移到相邻图层。

4. **Page Up/Down** 在父级内升降，**Home/End** 置顶或置底。这样无法让子对象越过父级的同级对象。
