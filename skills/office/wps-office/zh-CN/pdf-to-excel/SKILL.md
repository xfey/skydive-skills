---
name: wps-office-pdf-to-excel
title: "PDF 表格转 Excel 与合并方式"
description: "选择识别方式与跨页合并规则，控制 XLSX 工作表边界。"
app: wps-office
app_name: WPS Office
app_version: "Desktop"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["WPS PDF", "转为Excel", "原始页面", "合并工作表", "逐页分表"]
sources:
  - title: "WPS PDF PDF转Excel功能使用指南"
    url: "https://help.wps.cn/c/pdf-gszh/2080534253908807682"
  - title: "Guide to Using PDF to Excel Feature in WPS PDF for Mac"
    url: "https://help.wps.com/c/wps-pdf-editing-collaboration/2082360719985422338-guide-to-using-pdf-to-excel-feature-in-wps-pdf-for-mac"
---

# PDF 表格转 Excel 与合并方式

在 WPS PDF 中选 `转换 > 转为Excel`，在转换窗口限定需要的页码。此功能可能需会员。

1. Mac 扫描页先做 OCR，列错位时可选精确转换。Windows 的 **转换模式** 可选 **标准件转换** 或 **扫描件转换**。

2. 在 **合并方式** 中，相同表头且列位置一致的连续页面选 **多页合成一个工作表**。

![原始页面 · 合并工作表 · 逐页分表](./assets/pdf-to-excel.svg)

3. 版式不一致时分表输出。Windows 可选 **每页转换成一个工作表**，部分 Mac 版本还可按识别出的表格分开。

4. 设输出目录并开始转换。在 XLSX 中检查跨页重复表头、合并单元格及数值是否被识别为文本。
