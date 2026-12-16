---
name: inkscape-filter-editor
title: "滤镜编辑器的输入与区域"
description: "连接滤镜基元的输出，为偏移或模糊像素留出范围。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["滤镜编辑器", "源不透明度", "高斯模糊", "合并"]
sources:
  - title: "Inkscape · 入门指南 · Filters"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/filters.html"
  - title: "Inkscape · 1.4.2 源码 · filter-effects-dialog.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/filter-effects-dialog.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 滤镜编辑器的输入与区域

连接滤镜基元的输出，为偏移或模糊像素留出范围。

1. 打开**滤镜 → 滤镜编辑器**。新建滤镜并勾选，将其用于选中对象。多个对象可共用一个定义。

2. 添加**高斯模糊**，输入连接**源不透明度**可取剪影，连接**源图形**可包含颜色。设置横纵标准差。

![滤镜编辑器的输入与区域 · 源不透明度 · 高斯模糊 · 偏移与合并](./assets/controls.svg)

3. 将模糊结果接入偏移基元，设定 X/Y 位移。用合并基元先接偏移结果，最后接源图形，使原图位于上方。

4. 在效果超出对象的方向扩大滤镜区域。通常预留约三倍标准差再加位移即可容纳可见模糊。
