---
name: inkscape-color-proofing
title: "ICC 显示配置与屏幕打样"
description: "模拟输出设备，并标识超出其色域的颜色。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["色彩管理", "ICC", "打样", "色域警告"]
sources:
  - title: "Inkscape · 入门指南 · Colors"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/color.html"
  - title: "Inkscape · 1.4.2 源码 · inkscape-preferences.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/inkscape-preferences.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# ICC 显示配置与屏幕打样

模拟输出设备，并标识超出其色域的颜色。

1. 打开**首选项 → 输入/输出 → 色彩管理**。选择当前显示器对应的特性文件，另行设置输出设备配置。

2. 在**打样**中启用**在屏幕上模拟输出**，选择目标设备配置。设置设备色彩对应方式，将源颜色映射到其色域。

![ICC 显示配置与屏幕打样 · 原始颜色 · 设备色域 · 色域警告](./assets/controls.svg)

3. 启用**标识出色彩范围**，选择容易与原图分辨的警告色。在暗部比较黑点补偿开关前后的结果。

4. 切换**视图 → 色彩管理**对比预览。显示模拟保留 SVG 颜料值，不会生成 CMYK 交付文件。
