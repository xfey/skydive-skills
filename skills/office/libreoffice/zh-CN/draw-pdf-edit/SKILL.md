---
name: libreoffice-draw-pdf-edit
title: "在 Draw 导入 PDF 与合并文本"
description: "编辑导入的页面对象，合并零散文本并保留 ODG 源稿。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Draw", "PDF", "合并文本", "ODG"]
sources:
  - title: "Consolidate Text Boxes"
    url: "https://help.libreoffice.org/latest/zh-CN/text/sdraw/01/consolidatetext.html"
  - title: "打开文档"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/guide/doc_open.html"
  - title: "PDF Export General"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/ref_pdf_export_general.html"
---

# 在 Draw 导入 PDF 与合并文本

在 Draw 中用`文件 > 打开`载入普通 PDF。混合 PDF 可能直接打开内嵌的可编辑文档。

1. 在页面窗格中切换页面。双击导入文字编辑片段，或选中图形调整位置。

2. 选中相关文本框，执行`形状 > 合并文本`。程序会参考标点推断段落，合并后可再调整分段与间距。

![PDF 页面 · 合并文本 · 导出](./assets/draw-pdf-edit.svg)

3. 字体替换会改变行长。扫描页可能只有一张位图，没有可合并的文本对象。

4. 将可编辑绘图保存为 `.odg`，用`文件 > 导出为 > 导出为 PDF`生成新文件。
