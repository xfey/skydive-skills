---
name: zotero-pdf-navigation
title: "PDF 大纲、缩略图、页码与元数据"
description: "按书签定位，校正印刷页码，并区分附件信息与引文使用的元数据。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["显示大纲", "缩略图", "编辑页码", "附件信息"]
sources:
  - title: "Zotero · Zotero PDF Reader and Note Editor"
    url: "https://www.zotero.org/support/pdf_reader"
  - title: "Zotero · Zotero Item Types and Fields"
    url: "https://www.zotero.org/support/kb/item_types_and_fields"
  - title: "Zotero 8 · zh-CN · reader.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/reader.ftl"
---

# PDF 大纲、缩略图、页码与元数据

在 PDF 侧边栏点**显示大纲**，展开内嵌书签或用**搜索大纲**。文件没有书签时大纲可能为空。

1. 用**显示缩略图**按版面定位。右击选中的缩略图可选**逆时针旋转**或**顺时针旋转**。旋转会改变文件，需要原版时先留副本。

2. 若前置页使印刷页码错位，在注释菜单选**编辑页码…**，填入引用定位所需的印刷页码。

![文件第 7 页 → 印刷第 1 页 · 文件第 8 页 → 印刷第 2 页 · 上级条目信息 → 标题和作者](./assets/pdf-navigation.svg)

3. 个别修正选**此注释**，连续偏移选“该页面和之后的页面。”调整页码标签不会改变页面顺序。

4. 回到文库选 PDF 查看**附件信息**。选上级条目，在**信息**中编辑标题、创建者和 DOI。这会改变引文数据，不会改写 PDF 内嵌的文档属性。
