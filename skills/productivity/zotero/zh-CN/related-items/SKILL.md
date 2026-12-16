---
name: zotero-related-items
title: "条目之间的双向关联"
description: "关联不同版本、章节或独立笔记，保留各自的元数据与引用身份。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["相关", "独立笔记", "文库和分类"]
sources:
  - title: "Zotero · Related Items"
    url: "https://www.zotero.org/support/related"
  - title: "Zotero · Notes"
    url: "https://www.zotero.org/support/notes"
  - title: "Zotero 8 · zh-CN · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.ftl"
---

# 条目之间的双向关联

选择条目，在右侧**相关**栏点 **+**。可选目标来自同一文库，也能选择当前分类以外的条目。

1. 按住 `⌘`（`Ctrl`）选择不相邻行，按住 `Shift` 连选，点**确定**后各条目分别与起始记录建立关联。

2. 点击相关标题即可跳转，目标的**相关**栏也会列出原记录。A 关联 B、B 关联 C 时，A 和 C 不会自动关联。

![A 关联 B → A ↔ B · B 关联 C → B ↔ C · A 与 C → 不自动关联](./assets/related-items.svg)

3. 将独立笔记关联至多篇文献，可保留笔记自己的分类。关联不同版次时，每个版本仍有各自的年份、标识符和附件。

4. 用相关行旁的移除控件解除双向关系，两条记录及其分类归属均保留。
