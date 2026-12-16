---
name: inkscape-tiled-clones
title: "平铺克隆的对称与偏移"
description: "按行列变换生成关联阵列。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["创建平铺克隆", "对称", "偏移", "白描"]
sources:
  - title: "Inkscape · 入门指南 · Cloning Objects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/cloning-objects.html"
  - title: "Inkscape · 1.4.2 源码 · clonetiler.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/clonetiler.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 平铺克隆的对称与偏移

按行列变换生成关联阵列。

1. 选择单个原始对象或群组，打开**编辑 → 克隆 → 创建平铺克隆**。简单平移选 **P1**，也可选带旋转或镜像的对称组。

2. 指定行列或要填满的物理范围。在**偏移**中输入单元宽高的附加百分比。每行 X 偏移 50% 可错开各行。

![平铺克隆的对称与偏移 · P1 平移 · 逐行偏移 · 逐列缩放](./assets/controls.svg)

3. 分别设置行和列的缩放及旋转增量。用**白描**按阵列下方的图像改变克隆属性。

4. 按**创建**。首个克隆可能盖住原对象。用 **Shift+D** 重新选中源对象，按**去除**清除同级平铺克隆。**重置**清空参数。
