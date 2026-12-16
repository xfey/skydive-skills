---
name: zotero-full-text-search
title: "快速搜索模式与全文索引"
description: "切换元数据、笔记或附件全文的搜索范围，排查文件检索遗漏。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["快速搜索", "所有内容", "附件内容", "重建条目索引"]
sources:
  - title: "Zotero 8 · Default preferences"
    url: "https://github.com/zotero/zotero/blob/8.0/defaults/preferences/zotero.js"
  - title: "Zotero · Searching"
    url: "https://www.zotero.org/support/searching"
  - title: "Zotero · Search"
    url: "https://www.zotero.org/support/preferences/search"
  - title: "Zotero 8 · zh-CN · zotero.properties"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.properties"
---

# 快速搜索模式与全文索引

选中分类或文库根节点，按 `⇧⌘K`（`Ctrl+Shift+K`）聚焦**快速搜索**。点击搜索图标旁的菜单切换范围。

1. **标题、创建者、年份**限定主要书目字段。**所有字段和标签**包含笔记，**所有内容**还覆盖已索引附件。短语可用英文双引号括起后按 `Return`（`Enter`）。

2. 只搜全文可用**编辑 > 高级搜索**中的**附件内容**。PDF、EPUB、HTML 和纯文本可建立索引。纯图片扫描件需要先有文本层。

![标题、创建者、年份 → 主要字段 · 所有字段和标签 → 含笔记 · 所有内容 → 含已索引全文](./assets/full-text-search.svg)

3. 选中附件查看**已索引**状态。在漏检的页面上尝试选择文字。若能正确复制，右击文件选**重建条目索引**。

4. 若总是漏掉末尾页，检查**设置 > 搜索**中的字符和页数上限。提高上限后重新索引相关附件，索引过程在后台进行。
