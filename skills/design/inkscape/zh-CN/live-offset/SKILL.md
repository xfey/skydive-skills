---
name: inkscape-live-offset
title: "实时偏移的交点与斜切限制"
description: "按指定距离偏移轮廓并控制锐角连接。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["偏移", "LPE", "交点", "斜切限制"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-offset.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-offset.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 实时偏移的交点与斜切限制

按指定距离偏移轮廓并控制锐角连接。

1. 在**路径 → 路径效果**添加**偏移**。先选单位再输入有符号距离。闭合轮廓上正值向外扩张，负值向内收缩。

2. 用 **N** 拖动偏移点。复杂路径可关闭**实时更新**，松开后再计算。

![实时偏移的交点与斜切限制 · 偏移距离 · 圆弧连接 · 斜面连接](./assets/controls.svg)

3. 在**交点**选择倒圆、斜面或尖角。尖角会延伸两条直边直到相交，夹角越锐，尖端越长。

4. 降低斜切限制可截短尖刺。**强制斜切**会覆盖该限制。增大偏移量后注意检查狭窄凹口。
