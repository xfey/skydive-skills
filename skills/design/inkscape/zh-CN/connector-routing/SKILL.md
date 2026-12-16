---
name: inkscape-connector-routing
title: "正交连接线与避障布线"
description: "让端点跟随移动对象，并控制绕行间距。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["连接工具", "正交", "弯曲度", "空隙"]
sources:
  - title: "Inkscape · 入门指南 · Ways of Drawing in Inkscape"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/ways-drawing.html"
  - title: "Inkscape · 1.4.2 源码 · connector-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/connector-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 正交连接线与避障布线

让端点跟随移动对象，并控制绕行间距。

1. 启用**连接工具 (O)**。悬停在对象上显示连接柄，从此柄拖到另一对象的连接柄。

2. 用 **S** 移动任一对象。已连接的端点随对象移动。将自由端拖到连接柄上可重新连接。

![正交连接线与避障布线 · 连接端点 · 正交 · 绕行障碍](./assets/controls.svg)

3. 选择正交布线生成直角转折，选择折线布线允许斜段。提高弯曲度可使转折变圆。

4. 在工具栏将途经图形设为障碍并设置空隙。空隙越大，绕行时与障碍边界保持的距离越大。
