---
name: zotero-embedded-annotations
title: "导入内嵌注释与导出带标记的 PDF"
description: "将只读标记转入 Zotero 管理，或导出嵌入数据库注释的 PDF 副本。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["导入注释", "导出 PDF", "打开文件目录"]
sources:
  - title: "Zotero · Why does Zotero store PDF annotations in its database instead of in the PDF file?"
    url: "https://www.zotero.org/support/kb/annotations_in_database"
  - title: "Zotero · Zotero PDF Reader and Note Editor"
    url: "https://www.zotero.org/support/pdf_reader"
  - title: "Zotero 8 · zh-CN · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.properties"
---

# 导入内嵌注释与导出带标记的 PDF

在 Zotero 打开 PDF。带锁的注释表示内嵌的只读标记，仍可在笔记中摘录。

1. 需要编辑时，在阅读器选**文件 > 导入注释…**。支持的注释会转入数据库并从 PDF 移除以避免重复。要保留原始内嵌标记时先复制文件。

2. Zotero 新建的注释按数据同步。外部 PDF 查看器打开底层文件时看不到只存在数据库中的标记。

![PDF 只读标记 → 导入注释 · 数据库中的标记 → 导出 PDF · 原始文件 → 打开文件目录](./assets/embedded-annotations.svg)

3. 需要带标记的副本时，选中文库中的 PDF 执行**文件 > 导出 PDF…**，或在阅读器选**文件 > 另存为…**，输出时包含注释。

4. 要复制底层文件，右击附件选**打开文件目录**，在文件管理器中复制。文件原本内嵌的标记仍会保留。
