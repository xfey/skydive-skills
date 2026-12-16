---
name: libreoffice-calc-external-links
title: "外部数据链接与刷新"
description: "引入链接区域，设置刷新间隔，修复源文件路径。"
app: libreoffice
app_name: LibreOffice
app_version: "25.x / 26.x"
category: office
lang: zh-CN
os: [macos, windows, linux]
tags: ["LibreOffice Calc", "外部链接", "更新", "网页查询"]
sources:
  - title: "在表格中插入外部数据 (WebQuery)"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/webquery.html"
  - title: "Edit External Links"
    url: "https://help.libreoffice.org/latest/zh-CN/text/shared/01/02180000.html"
  - title: "Referencing a Cell in Another Sheet"
    url: "https://help.libreoffice.org/latest/zh-CN/text/scalc/guide/cellreferences.html"
---

# 外部数据链接与刷新

选中目标区域左上角单元格，打开 Calc 的`工作表 > 外部链接`。

1. 输入文件路径或网址并按回车。选择电子表格的命名区域或识别到的 HTML 表格。

2. 按秒设置刷新间隔即可定期导入。为源数据增加行后链接区域的扩展留出空间。

![来源 · 区域 · 刷新](./assets/calc-external-links.svg)

3. 通过`编辑 > 链接到外部文件`更新链接、更改源文件或断开链接并保留当前数据。

4. 只需引用一个值时，在目标格输入 `=`，切到另一已打开文件选取单元格，确认后生成外部引用公式。
