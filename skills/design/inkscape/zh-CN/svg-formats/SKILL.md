---
name: inkscape-svg-formats
title: "Inkscape SVG、纯 SVG 与优化的 SVG"
description: "保留可编辑主文件，并控制交付 SVG 所含的元数据。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["Inkscape SVG", "纯SVG", "优化的SVG", "Scour"]
sources:
  - title: "Inkscape · 入门指南 · Saving Your Work"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/saving.html"
  - title: "Inkscape · 1.4.2 源码 · svg.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/svg.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# Inkscape SVG、纯 SVG 与优化的 SVG

保留可编辑主文件，并控制交付 SVG 所含的元数据。

1. 用**文件 → 另存为**（**⇧⌘S**，**Ctrl+Shift+S**）保存 Inkscape SVG 主文件，保留参考线、页面定义和实时效果参数等编辑数据。

2. 用**文件 → 保存副本**（**⇧⌥⌘S**，**Ctrl+Shift+Alt+S**）输出**纯SVG**。它移除编辑器专有数据并保留标准 SVG 图形。

![Inkscape SVG、纯 SVG 与优化的 SVG · Inkscape SVG · 纯 SVG · 优化的 SVG](./assets/controls.svg)

3. 选**优化的SVG**进入 Scour 选项。较高数值精度可保留几何细节。缩短或移除 ID 可能破坏外部 CSS 与脚本引用。

4. 保留 viewBox 以便缩放放置。另行检查链接图像与字体，因为清除元数据不会自动打包这些依赖。
