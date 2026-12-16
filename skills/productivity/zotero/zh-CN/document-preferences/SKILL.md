---
name: zotero-document-preferences
title: "文档样式、自动更新与引注存储"
description: "切换单篇文档的 CSL 样式，延后耗时刷新，区分域、引用标记与书签。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["文档首选项", "自动更新引注", "书签"]
sources:
  - title: "Zotero · Using the Zotero Word Plugin"
    url: "https://www.zotero.org/support/word_processor_plugin_usage"
  - title: "Zotero · Using the Zotero LibreOffice Plugin"
    url: "https://www.zotero.org/support/libreoffice_writer_plugin_usage"
  - title: "Zotero 8 · zh-CN · integration.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/integration.ftl"
---

# 文档样式、自动更新与引注存储

在 Word 打开 **Zotero > 文档首选项**，或用 Writer 工具栏的相应控件。设置**参考文献样式**与**语言**，同步改变引注和参考文献表。

1. 注释体例可选**脚注**或**尾注**。注号、分隔线及段落样式由文字处理软件控制。

2. 长文档可取消**自动更新引注**以延后插入时的重算。输出前点**刷新**，统一更新编号、同名消歧和参考文献表。

![Word → 域 · LibreOffice → 引用标记 · 跨软件协作 → 书签](./assets/document-preferences.svg)

3. Word 默认使用域，Writer 的 ODT 文档使用引用标记。**引注存储为书签**适合 Word 与 LibreOffice 交换，容易被误改且不能用于脚注。

4. 样式使用刊名缩写时，**使用 MEDLINE 期刊缩写**会覆盖文库中的缩写。取消勾选即可使用条目保存的期刊缩写。
