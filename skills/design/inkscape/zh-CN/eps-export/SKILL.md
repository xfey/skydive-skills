---
name: inkscape-eps-export
title: "EPS 级别与透明度限制"
description: "准备单页 PostScript 图形并控制位图替代输出。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["EPS", "PostScript", "透明度", "栅格化分辨率"]
sources:
  - title: "Inkscape · 入门指南 · Exporting to other File Formats"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/export-other-formats.html"
  - title: "Inkscape · 1.4.2 源码 · cairo-ps-out.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/extension/internal/cairo-ps-out.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# EPS 级别与透明度限制

准备单页 PostScript 图形并控制位图替代输出。

1. 单页文档按 **⇧⌥⌘S**（**Ctrl+Shift+Alt+S**）执行**文件 → 保存副本**，选**封装的PostScript**。若只输出较大文档的一部分，在**文件 → 导出**中选 EPS。

2. PostScript 级别 3 支持更多渐变功能。接收端要求时限制为级别 2，更多效果可能需要位图替代。

![EPS 级别与透明度限制 · EPS 边界 · 文字轮廓 · 位图替代](./assets/controls.svg)

3. 在文字输出选项选择嵌入字体或将文字转换为路径。接收端缺少字体时，转换字形可避免替换。

4. EPS 不支持实时透明通道。准备预期底色并设置滤镜栅格化分辨率。提高 DPI 可改善栅格区域清晰度，也会增大文件。
