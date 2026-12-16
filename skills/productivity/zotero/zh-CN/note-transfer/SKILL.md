---
name: zotero-note-transfer
title: "将 Zotero 笔记插入 Word 或 LibreOffice"
description: "用“添加笔记”插入动态引注，或通过拖放传递排版后的文本。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["添加笔记", "笔记格式", "Word", "LibreOffice"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Zotero PDF Reader and Note Editor"
    url: "https://www.zotero.org/support/pdf_reader"
  - title: "Zotero · Export"
    url: "https://www.zotero.org/support/preferences/export"
  - title: "Zotero 8 · zh-CN · integration.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/integration.ftl"
---

# 将 Zotero 笔记插入 Word 或 LibreOffice

在 Word 的 Zotero 选项卡或 LibreOffice 的 Zotero 工具栏中，定位光标后点**添加笔记**。在选择器中搜索笔记，选中后确认。

1. 从注释提取的笔记默认带引注。保留这些引注，插件才能在插入时将它们转换成文档引注。

2. 在 Zotero 修正文献数据后点**刷新**。插入的正文是副本，日后编辑原笔记的段落不会改写文档。

![添加笔记 → 动态引注 · 拖放笔记 → 格式化副本 · 修改原笔记 → 正文不联动](./assets/note-transfer.svg)

3. 只需排版后的文本时，把**设置 > 导出 > 快速复制 > 笔记格式**设为**富文本/HTML**，再将笔记行拖入文档。这种方式不生成动态引注域。

4. 面向纯文本编辑器可选择 Markdown。若输出含回到 Zotero 的链接，接收者需要具备对应文库和附件的访问权限。
