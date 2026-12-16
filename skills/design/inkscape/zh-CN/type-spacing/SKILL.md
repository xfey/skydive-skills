---
name: inkscape-type-spacing
title: "字距、字母间距与基线偏移"
description: "分别调整字偶、选区间距和单个字符的旋转。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["水平字距调整", "字母间距", "下标", "上标", "字符旋转"]
sources:
  - title: "Inkscape · 入门指南 · Moving and Rotating Letters"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/moving-and-rotating-letters.html"
  - title: "Inkscape · 1.4.2 源码 · text-tool.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/tools/text-tool.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 字距、字母间距与基线偏移

分别调整字偶、选区间距和单个字符的旋转。

1. 用**文本工具 (T)** 把光标放在普通文字的字符之间。按 **⌥←/→**（**Alt+左/右**）按屏幕步长调整水平字距，加按 **Shift** 为十步。

2. 选中文字范围，在工具栏设置字母间距或单词之间的间距。用 **⌥,** 和 **⌥.**（**Alt+,** 和 **Alt+.**）缩紧或扩展字距。

![字距、字母间距与基线偏移 · 字偶间距 · 字母间距 · 下标](./assets/controls.svg)

3. 用 **⌥↑/↓**（**Alt+上/下**）上下微调。在字符旋转栏输入角度，可分别旋转选中字形。

4. 用上标或下标按钮缩小并上移或下移文字。**文字 → 移除手工字距调整**可清除手动字符定位。
