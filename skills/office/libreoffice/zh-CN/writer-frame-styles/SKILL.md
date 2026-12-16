---
name: libreoffice-writer-frame-styles
title: "框架样式与文字续排"
description: "复用框架尺寸与边框，将溢出文字续排至下一框架。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Writer", "框架样式", "链接框架", "文字溢出"]
sources:
  - title: "插入、编辑和链接框架"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/guide/text_frame.html"
  - title: "Writer 中的样式"
    url: "https://help.libreoffice.org/latest/zh-CN/text/swriter/01/05130000.html"
---

# 框架样式与文字续排

用`插入 > 框架 > 框架`建立文本框架。单击边框操作容器，单击内部编辑文字。

1. 选中边框，在`视图 > 样式`的**框架样式**中双击条目。编辑样式可统一边框、间距及环绕设置。

2. 给首个框架指定固定高度。自动高度会随内容增长，文字可能不会溢出。

![框架样式 · 固定高度 · 链接框架](./assets/writer-frame-styles.svg)

3. 选中首个框架，点击框架工具栏上的**链接框架**，再单击空白目标框架。

4. 编辑时文字沿链接顺序重排。断开链接后溢出文字回到上游框架，可能因高度不足而隐藏。
