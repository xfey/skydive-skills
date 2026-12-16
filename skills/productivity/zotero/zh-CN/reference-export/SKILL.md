---
name: zotero-reference-export
title: "导出 RIS、BibLaTeX、CSL JSON 与 Zotero RDF"
description: "按接收工具选取格式，并在支持时打包笔记、存储文件或带注释的 PDF。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["导出分类", "Zotero RDF", "导出笔记", "导出文件"]
sources:
  - title: "Zotero · How do I import BibTeX or other standardized formats?"
    url: "https://www.zotero.org/support/kb/importing_standardized_formats"
  - title: "Zotero · Why does Zotero store PDF annotations in its database instead of in the PDF file?"
    url: "https://www.zotero.org/support/kb/annotations_in_database"
  - title: "Zotero 8 · zh-CN · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.properties"
---

# 导出 RIS、BibLaTeX、CSL JSON 与 Zotero RDF

整个文库用**文件 > 导出文献库…**，单个分类右击选**导出分类…**，多行记录则选**导出条目…**。

1. 常见文献管理工具可用 RIS。按接收端 TeX 工具链选 BibTeX 或 BibLaTeX。替换已有书目文件前核对引用关键词。

2. CSL JSON 向兼容处理器传递结构化引文数据。要交换分类和子条目等更丰富的 Zotero 信息时选 Zotero RDF。

![RIS / BibTeX → 书目交换 · CSL JSON → 引文处理器 · Zotero RDF → 记录和文件](./assets/reference-export.svg)

3. 按需勾选**导出笔记**和**导出文件**。**包括注释**将 Zotero 标记嵌入导出的 PDF。交付时保留整个输出文件夹，确保相对路径有效。

4. 可用选项因转换器而异。重新导入会创建新记录，可能失去与文档引注的关联。迁移时应退出 Zotero 并复制含数据库和存储文件的完整数据目录。
