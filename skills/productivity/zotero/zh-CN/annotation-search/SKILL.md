---
name: zotero-annotation-search
title: "在 Zotero 8 文库中跨文献检索注释"
description: "按摘录或评论筛选附件下的注释，批量添加标签并汇集到笔记。"
app: zotero
app_name: "Zotero"
app_version: "8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["文本注释", "注释评论", "隐藏不匹配的注释"]
sources:
  - title: "Zotero 8 · Release overview"
    url: "https://www.zotero.org/blog/zotero-8/"
  - title: "Zotero · Searching"
    url: "https://www.zotero.org/support/searching"
  - title: "Zotero 8 · zh-CN · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.ftl"
---

# 在 Zotero 8 文库中跨文献检索注释

在 Zotero 8 文库列表中展开上级条目，再展开 PDF、EPUB 或快照。注释作为单独的行列在附件下。7 中使用阅读器的注释侧边栏。

1. 按 `⇧⌘F`（`Ctrl+Shift+F`）打开**编辑 > 高级搜索**。**匹配**选**全部**，添加**条目类型 > 是 > 注释**，不勾选**只显示根级条目**。

2. 用**文本注释**查找所标原文，用**注释评论**查找个人解读。可增加**标签**条件缩小范围。保存搜索后即可从文库再次进入。

![条目类型 → 注释 · 文本注释 → 原文摘录 · 注释评论 → 个人解读](./assets/annotation-search.svg)

3. 在文库用**查看 > 隐藏不匹配的注释**收起无关行。选中匹配的注释，拖至左下角选择器中的标签即可批量标记。

4. 跨文献选择多条注释，条目窗格会按上级条目分组显示。右击选**通过注释创建笔记**，即可将选中内容汇成独立笔记。
