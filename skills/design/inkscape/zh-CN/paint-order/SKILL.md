---
name: inkscape-paint-order
title: "填充、描边与箭头的绘制次序"
description: "改变单个对象内部各绘制成分的遮盖关系。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["绘制次序", "填充", "描边", "箭头"]
sources:
  - title: "Inkscape · 入门指南 · Ordering Markers, Stroke and Fill"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ordering-markers-stroke-and-fill.html"
  - title: "Inkscape · 1.4.2 源码 · stroke-style.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/widget/stroke-style.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 填充、描边与箭头的绘制次序

改变单个对象内部各绘制成分的遮盖关系。

1. 打开**对象 → 填充与描边 → 描边线型**。在**次序**中按先绘制到后绘制读取各个组合。

2. 默认先填充，再描边，最后绘制箭头。因此居中描边会以一半宽度覆盖内部。

![填充、描边与箭头的绘制次序 · 描边在上 · 填充在上 · 箭头最后绘制](./assets/controls.svg)

3. 将描边放在不透明填充之前可遮住内半边。6 px 描边在直线边界外约显示 3 px。

4. 把箭头提前绘制可使描边覆盖其连接点。此顺序不改变对象堆叠或几何路径。
