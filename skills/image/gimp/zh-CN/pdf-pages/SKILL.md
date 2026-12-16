---
name: gimp-pdf-pages
title: "PDF 页面顺序与文字栅格化"
description: "导出合成页面或把图层依次变成页面，控制字体渲染方式。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["PDF", "图层", "页面顺序", "文字处理", "输出自动化"]
sources:
  - title: "GIMP 3.0 — Export As…"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-file-export-as.html"
  - title: "gimp/plug-ins/common/file-pdf-export.c at GIMP_3_0_0 · GNOME/gimp · GitHub"
    url: "https://github.com/GNOME/gimp/blob/GIMP_3_0_0/plug-ins/common/file-pdf-export.c"
---

# PDF 页面顺序与文字栅格化

PDF 页面尺寸取决于图像打印大小。导出器可把图层堆叠解释为页面序列。

`文件 > 导出为`，快捷键 **Cmd+Shift+E**（Windows/Linux 为 **Ctrl+Shift+E**）

1. 先设`图像 > 打印大小`，输入 **.pdf** 目标。决定是否忽略隐藏图层。
2. 单页合成关闭**图层作为页面**。开启时从底端图层向上生成页面。
3. 要顶层在前时启用逆序。嵌套组需保持整体时只用根级图层作页面。

![图层 · 页面顺序 · 文字处理](./assets/diagram.svg)

4. 字体显示正确时保留文字。比起文字可选性更在意替换和排版偏移时，可将文字层转为图像。
5. 重开 PDF 核对页数、纸张尺寸与换行。栅格页面需为目标物理尺寸留足像素。
