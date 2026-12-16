---
name: inkscape-document-resources
title: "文档元信息与链接媒体"
description: "定位依赖项，并在打包 SVG 前移除不用的定义。"
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: zh-CN
os: [macos, windows, linux]
tags: ["文档元信息", "清理文档", "链接图像", "媒体压缩包"]
sources:
  - title: "Inkscape · 入门指南 · Saving Your Work"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/saving.html"
  - title: "Inkscape · 1.4.2 源码 · document-resources.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/document-resources.cpp"
  - title: "Inkscape · 默认快捷键"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
  - title: "Inkscape · 简体中文界面翻译"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/po/zh_CN.po"
---

# 文档元信息与链接媒体

定位依赖项，并在打包 SVG 前移除不用的定义。

1. 打开**文件 → 文档元信息**检查字体、图像、样式与可复用定义。区分嵌入数据与文件引用。

2. 找到链接图像，需要便携时用右键菜单嵌入图像。嵌入会增大 SVG，外部更改不再同步。

![文档元信息与链接媒体 · 定义 · 链接图像 · 媒体归档](./assets/controls.svg)

3. 在副本上使用**文件 → 清理文档**移除无引用定义。为以后复用而保留的未使用渐变或符号也可能被清除。

4. 要连同外部媒体归档，在**文件 → 保存副本**中选择**压缩后并包含媒体的Inkscape SVG**。另行检查目标系统上的字体可用性。
