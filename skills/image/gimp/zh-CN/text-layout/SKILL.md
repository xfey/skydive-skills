---
name: gimp-text-layout
title: "可编辑文字框、间距与局部格式"
description: "控制换行、段落间距和局部格式，保留文字图层。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["文字", "字体", "字偶间距", "行距", "文字框"]
sources:
  - title: "GIMP 3.0 — Text"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-text.html"
  - title: "GIMP 3.0 — 文字"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-using-text.html"
  - title: "GIMP 3.0 — Fonts Dialog"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-font-dialog.html"
---

# 可编辑文字框、间距与局部格式

单击建立动态框，拖动建立会自动换行的固定框。

`工具 > 文字`，快捷键 **T**

1. 在工具选项或`窗口 > 可停靠对话框 > 字体`选字体。针对屏幕或打印明确设置字号单位。
2. 拖文字框控制柄限定宽度。换行后文字被遮住时增加框高。
3. 在工具选项中调整文字图层的对齐、首行缩进、行距和字距。

![动态框 · 固定宽度 · 行距](./assets/diagram.svg)

4. 在画布选中字符范围，用浮动工具栏改字体、大小、基线或字偶间距。清除局部格式可重新继承图层设置。
5. 用 **T** 点文字可修改。可能丢失编辑能力的像素变换前先再制文字层。
