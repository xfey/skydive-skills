---
name: zotero-epub-snapshots
title: "EPUB 注释与快照阅读模式"
description: "阅读可重排电子书，导入外部电子书标记，在 Zotero 8 中精简已保存的网页。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["EPUB", "导入电子书注释", "阅读模式", "快照"]
sources:
  - title: "Zotero 7 · Release overview"
    url: "https://www.zotero.org/blog/zotero-7/"
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero 8 · zh-CN · reader.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/reader.ftl"
---

# EPUB 注释与快照阅读模式

展开文库条目，双击 EPUB 或快照附件。点击上级条目的网址会前往在线站点，需打开快照附件才能阅读已保存的版本。

1. 在可重排 EPUB 中打开**外观**调整行高或页宽。EPUB 与快照均可选中文字高亮或加下划线。笔迹和页面文本框用于 PDF。

2. 激活 EPUB 后，选**文件 > 导入电子书注释…**读取 Calibre 或 KOReader 标记。对话框会显示识别的来源和注释数量。

![EPUB → 文字重排 · Calibre / KOReader → 导入标记 · 快照 → 阅读模式](./assets/epub-snapshots.svg)

3. 若缺少 KOReader 标记，选**选择其他文件…**并指定对应的 `metadata.epub.lua`。再次导入会更新之前从该电子书导入的注释。

4. 在 8 中打开支持的快照，启用阅读器的**阅读模式**以隐藏导航及页面杂项。在**外观**中调整间距。切回原视图可查看保存时的布局及省略内容。
