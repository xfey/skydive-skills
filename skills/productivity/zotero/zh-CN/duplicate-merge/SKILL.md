---
name: zotero-duplicate-merge
title: "重复条目、主记录与逐字段合并"
description: "调整候选集合，逐字段选取要保留的版本，维持已有引用。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["重复条目", "合并条目", "DOI", "ISBN"]
sources:
  - title: "Zotero · Duplicate Detection"
    url: "https://www.zotero.org/support/duplicate_detection"
  - title: "Zotero 8 · zh-CN · zotero.ftl"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/zotero.ftl"
---

# 重复条目、主记录与逐字段合并

打开文库下的**重复条目**。若隐藏，右击文库根节点选**显示重复条目**。检测会在同一文库内比对标题、DOI、ISBN 等元数据。

1. 点击一条结果会选中整组候选。按 `⌘`（`Ctrl`）单击可排除误匹配，按 `⌥`（`Alt`）单击可只选一行。不同版次应分别保留。

2. 在右侧顶部选择主条目的版本，以其字段为基础。对存在差异的字段，逐一用旁边的选择器换成另一版本的值。

![记录 A → 基础字段 · 记录 B → 正确 DOI · 合并记录 → 标签 A ∪ B](./assets/duplicate-merge.svg)

3. 核对选中数量。两条记录时点**合并 2 个条目**。合并后保留各自的分类归属和标签，文字处理软件插件也能识别合并关系。

4. 检测漏掉时，可在文库中多选同一类型的常规顶级记录，右击选择**合并条目…**。
