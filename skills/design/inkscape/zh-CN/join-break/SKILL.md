---
name: inkscape-join-break
title: "合并端点、跨接缺口与断开节点"
description: "区分把两点并为一点与在两点间添加线段。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["节点工具", "连接端点", "断开节点", "新线段"]
sources:
  - title: "Inkscape · 入门指南 · Node Tool Options"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/node-operations.html"
  - title: "Inkscape · 1.4.2 源码 · multi-path-manipulator.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tool/multi-path-manipulator.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 合并端点、跨接缺口与断开节点

区分把两点并为一点与在两点间添加线段。

1. 用**节点工具 (N)** 选择两个开放端点。若路径是独立对象，可先执行**路径 → 合并**（**⌘K**，**Ctrl+K**）使之成为同一路径的子路径。

2. **Shift+J** 将两个端点合成一个节点。分开的端点通常在中间相接，相邻区段随之移动。

![合并端点、跨接缺口与断开节点 · 两个端点 · 合并节点 · 跨接线段](./assets/controls.svg)

3. **⌥J**（**Alt+J**）添加连接线并保留两端位置。连接同一子路径的两端可闭合路径。

4. **Shift+B** 将内部节点断为重合端点。拖开一端可见断口。用**路径 → 分离**把断开的子路径变成独立对象。
