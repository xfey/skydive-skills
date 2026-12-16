---
name: inkscape-path-offsets
title: "向内偏移、向外偏移与链接偏移"
description: "沿轮廓改变距离，无须围绕中心缩放几何图形。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["向内偏移", "向外偏移", "动态偏移", "链接偏移"]
sources:
  - title: "Inkscape · 入门指南 · Editing Paths with the Node Tool"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/editing-paths.html"
  - title: "Inkscape · 1.4.2 源码 · menus.ui"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/ui/menus.ui"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 向内偏移、向外偏移与链接偏移

沿轮廓改变距离，无须围绕中心缩放几何图形。

1. 选择闭合路径。**路径 → 向内偏移**收缩边界，**向外偏移**按设定步长扩张。内部孔洞反向变化。

2. 用**路径 → 动态偏移**（**⌘J**，**Ctrl+J**）创建可拖动的距离。按 **N** 拖动菱形柄越过原轮廓即可改变正负方向。

![向内偏移、向外偏移与链接偏移 · 向内偏移 · 向外偏移 · 链接偏移](./assets/controls.svg)

3. **链接偏移**（**⌥⌘J**，**Ctrl+Alt+J**）产生一个关联对象。修改源对象会更新派生边界，偏移对象可独立设样式。

4. 当偏移量的两倍达到缝宽时，狭缝可能闭合。执行**对象转路径**可固定当前偏移轮廓。
