---
name: libreoffice-writer-autotext
title: "自动图文集与缩写展开"
description: "保存带字段的富文本片段，或用缩写插入纯文本。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "自动图文集", "缩写", "F3"]
sources:
  - title: "使用自动图文集"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/autotext.html"
  - title: "用于 LibreOffice Writer 的快捷键"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/04/01020000.html"
---

# 自动图文集与缩写展开

在 Writer 中选中要复用的内容，打开`工具 > 自动图文集`（`⌘F3`，Windows/Linux 为 `Ctrl+F3`）。

1. 选择类别，输入名称并调整自动建议的缩写。缩写重复时插入前需要选择条目。

2. 在**自动图文集**菜单中新建条目可保留格式和字段，选择仅文本的方式可去掉格式。

![选区 · 自动图文集 · F3](./assets/writer-autotext.svg)

3. 要保存内嵌图像，将其锚定为字符，并在选区中包含图像前后各至少一个文字字符。

4. 输入缩写后按 `F3`。编辑条目影响以后的插入。已插入的副本相互独立，其中的字段仍可更新。
