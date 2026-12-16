---
name: inkscape-rotate-copies
title: "绕原点旋转副本"
description: "创建可调节的放射重复并选择是否镜像扇区。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["旋转副本", "原点", "均匀分布", "万花筒"]
sources:
  - title: "Inkscape · 入门指南 · Live Path Effects"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/live-path-effects.html"
  - title: "Inkscape · 1.4.2 源码 · lpe-copy_rotate.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/live_effects/lpe-copy_rotate.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 绕原点旋转副本

创建可调节的放射重复并选择是否镜像扇区。

1. 在**路径 → 路径效果**添加**旋转副本**。用 **N** 放置原点与起点，两点间距控制径向位置。

2. 输入副本数量。**均匀分布**将步长设为 **360° / 副本数**，覆盖手动旋转角。

![绕原点旋转副本 · 原点 · 局部圆弧 · 均匀分布](./assets/controls.svg)

3. 关闭均匀分布可留下开口。改变起始角可转动整个序列并保持间隔。

4. 可交替镜像副本，或选**万花筒**构造扇区。使用分割元素并取消样式链接即可分别设色。
