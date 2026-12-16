---
name: zotero-reference-import
title: "导入文献文件、剪贴板数据与 PDF 文件夹"
description: "导入结构化书目，重建文件夹层级，并选择复制文件或链接原件。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["从剪贴板导入", "RIS", "BibLaTeX", "CSL JSON"]
sources:
  - title: "Zotero 8.0 · Desktop menus"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/content/zotero/zoteroPane.xhtml"
  - title: "Zotero · How do I import BibTeX or other standardized formats?"
    url: "https://www.zotero.org/support/kb/importing_standardized_formats"
  - title: "Zotero · Importing from Other Reference Managers"
    url: "https://www.zotero.org/support/moving_to_zotero"
  - title: "Zotero 8 · zh-CN · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.ftl"
---

# 导入文献文件、剪贴板数据与 PDF 文件夹

按 `⇧⌘I`（`Ctrl+Shift+I`）打开导入向导，或选择**文件 > 导入… > 文件（BibTeX、RIS、Zotero RDF 等）**，选取 RIS、BibTeX、BibLaTeX、CSL JSON 或 Zotero RDF 等结构化文件。

1. 保持勾选**将导入的分类和条目放入新分类**，便于单独查看本批次。导入 RDF 包时保留 RDF 与附件的原始相对位置。

2. 复制了 RIS 或 BibTeX 数据时用**文件 > 从剪贴板导入**，快捷键为 `⌥⇧⌘I`（`Ctrl+Shift+Alt+I`）。普通排版后的参考文献段落缺少这些导入器所需的字段标记。

![RIS / BibTeX → 结构化记录 · PDF 目录 → 分类层级 · 剪贴板 → 解析书目](./assets/reference-import.svg)

3. 导入目录时选**一个存放 PDF 及其他文件的文件夹**，指定文件类型并勾选**将文件夹结构重建为分类**以保留层级。

4. 在**文件处理**中选择由 Zotero 管理副本，或用**链接到文件的原始位置**保留外部路径。再次导入重叠数据前检查**重复条目**。
