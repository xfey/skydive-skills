---
name: zotero-live-bibliography
title: "动态参考文献表与取消链接的提交副本"
description: "添加未引用文献，刷新文库改动，仅在提交副本中解除引注链接。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["添加/编辑参考文献表", "刷新", "取消链接引注"]
sources:
  - title: "Zotero · Using the Zotero Word Plugin"
    url: "https://www.zotero.org/support/word_processor_plugin_usage"
  - title: "Zotero · Using Zotero with Google Docs"
    url: "https://www.zotero.org/support/google_docs"
  - title: "Zotero 8 · zh-CN · integration.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/integration.ftl"
---

# 动态参考文献表与取消链接的提交副本

将光标置于文末列表位置，在 Word 或 Google 文档选 **Zotero > Add/Edit Bibliography**（添加/编辑参考文献表），或用 LibreOffice 对应按钮。列表依据文档引注生成。

1. 再次执行该命令打开**编辑参考文献表**。可从文库加入未在正文引用的作品，或从列表移除某项而保留正文引注。

2. 在文库中修正元数据，再点**刷新**。直接修改生成的列表可能被覆盖，在编辑器内手动覆盖条目则可能阻止其自动更新。

![动态引注 → 动态参考文献表 · 刷新后复制 → 两份文档 · 副本取消链接 → 静态文本](./assets/live-bibliography.svg)

3. 最后一次刷新后另存独立文档副本，保留带链接的原稿供返修。Google 文档在下载前先用**文件 > 复制…**。

4. 仅在副本选 **Zotero > Unlink Citations**（取消链接引注）并确认。动态引注和参考文献表会不可逆地转成普通文本。最后的排版微调在副本中完成。
