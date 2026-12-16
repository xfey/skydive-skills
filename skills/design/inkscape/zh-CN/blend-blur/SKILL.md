---
name: inkscape-blend-blur
title: "混合模式、群组不透明度与模糊"
description: "控制重叠区域合成与柔边范围。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["混合模式", "相乘", "滤色", "模糊", "不透明度"]
sources:
  - title: "Inkscape · 入门指南 · The Fill and Stroke Dialog"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/fill-and-stroke-dialog.html"
  - title: "Inkscape · 1.4.2 源码 · fill-and-stroke.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/fill-and-stroke.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 混合模式、群组不透明度与模糊

控制重叠区域合成与柔边范围。

1. 打开**对象 → 填充与描边**（**⇧⌘F**，**Ctrl+Shift+F**）。选中上层对象，在有色背景上比较混合模式。

2. 对归一化的不透明通道，相乘为 **a × b**，滤色为 **1 − (1 − a)(1 − b)**。白色不影响相乘，黑色不影响滤色。

![混合模式、群组不透明度与模糊 · 相乘 · 滤色 · 模糊](./assets/controls.svg)

3. 按 **⌘G**（**Ctrl+G**）组成群组并降低群组不透明度，可整体淡化。逐个降低时重叠处会累积不透明度。

4. 提高**模糊**使边缘柔化。若光晕被截断，在**滤镜 → 滤镜编辑器**中检查并扩大滤镜区域。
