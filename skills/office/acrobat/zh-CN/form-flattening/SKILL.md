---
name: acrobat-form-flattening
title: "拼合表单域、批注与打印外观"
description: "按保留范围选 PDF 优化器、印前检查修正或打印输出，生成静态副本。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["拼合表单域", "印前检查", "PDF 优化器", "打印"]
sources:
  - title: "PDF 优化器设置"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/create-documents/optimize-pdfs/pdf-optimizer-settings.html"
  - title: "使用“印前检查”工具更正问题区域 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/correcting-problem-areas-preflight-tool.html"
  - title: "打印 PDF 表单"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/work-with-pdf-forms/share-forms/print-forms.html"
---

# 拼合表单域、批注与打印外观

按保留范围选 PDF 优化器、印前检查修正或打印输出，生成静态副本。

1. 选`文件 > 另存为其他 > 优化的 PDF`（Windows 从**菜单**进入）。在**放弃对象**勾选**拼合表单域**，关闭无关优化并另存。字段外观并入页面内容。

2. **放弃用户数据**中的**放弃所有注释、表单和多媒体**会删除这些对象，可能丢失已填值。保留交互原件供后续修改或导出数据。

![优化器 → 字段并入页面 · 印前检查 → 字段与批注 · 打印 → 可打印内容](./assets/form-flattening.svg)

3. 更大范围用`所有工具 > 使用印刷生产 > 印前检查`，在**单个修正**中搜`拼合`，看说明是否同时包含批注和表单域，再对副本执行**修正**。透明度拼合另有用途。

4. 打印按 `⌘P`（Windows `Ctrl+P`），选**注释和表单 > 文档**输出页面与值，**文档和标记**还含注释。用可用的 PDF 打印机输出可能丢失链接、标签及签名有效性。**仅表单字段**省略底页。
