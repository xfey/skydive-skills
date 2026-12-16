---
name: inkscape-palette-swatches
title: "调色板与文档色卡"
description: "使用固定调色板颜色，或将多个对象链接到可编辑色卡。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["调色板", "色卡", "文档色卡", "锁定色卡"]
sources:
  - title: "Inkscape · 入门指南 · The Color Palette"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/palette.html"
  - title: "Inkscape · 1.4.2 源码 · swatches.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/swatches.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 调色板与文档色卡

使用固定调色板颜色，或将多个对象链接到可编辑色卡。

1. 单击底部色块设置填充，**Shift 单击**设置描边。用调色板菜单切换色库或导入支持的色板文件。

2. 按 **⇧⌘W**（**Ctrl+Shift+W**）打开**视图 → 色卡**，在较大的色板中查找。用右键菜单锁定常用色卡。

![调色板与文档色卡 · 调色板 · 共用色卡 · 关联颜色](./assets/controls.svg)

3. 要共用定义，在**填充与描边**中选色卡填充，新建或选择文档色卡。给其他对象应用同一色卡。

4. 编辑文档色卡会更新引用它的对象。应用普通调色板颜色会替换对应通道的链接。
