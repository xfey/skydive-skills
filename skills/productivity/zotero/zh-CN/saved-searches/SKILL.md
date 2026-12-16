---
name: zotero-saved-searches
title: "保存搜索与嵌套布尔条件"
description: "嵌套“全部”和“任意”条件，控制跨上级条目与附件的匹配。"
app: zotero
app_name: "Zotero"
app_version: "7–8"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["高级搜索", "匹配", "保存的搜索", "分类"]
sources:
  - title: "Zotero · Searching"
    url: "https://www.zotero.org/support/searching"
  - title: "Zotero · Collections and Tags"
    url: "https://www.zotero.org/support/collections_and_tags"
  - title: "Zotero 8 · zh-CN · searchbox.dtd"
    url: "https://github.com/zotero/zotero/blob/8.0/chrome/locale/zh-CN/zotero/searchbox.dtd"
---

# 保存搜索与嵌套布尔条件

按 `⇧⌘F`（`Ctrl+Shift+F`）打开**编辑 > 高级搜索**。选择文库，设置字段、比较方式和值，点 **+** 增加条件。

1. **匹配**选**全部**表示“且”，选**任意**表示“或”。**搜索子分类**扩展分类条件，**只显示根级条目**排除子条目行。

2. 启用**包含匹配项的上级和子条目**可关联上下级。选择**全部**时，上级标题和子附件内容可分别满足两行条件。

![S1 · 任意 → A 或 B · S2 · 任意 → C 或 D · S3 · 全部 → S1 且 S2](./assets/saved-searches.svg)

3. 点**搜索**，再点**保存搜索结果**并命名。结果会随记录变化更新。右击已保存的搜索选**编辑已保存搜索**可修改条件。

4. 要实现 `(A 或 B) 且 (C 或 D)`，先将两组分别按**任意**保存。在第三个搜索中选**全部**，用两行**分类 > 是**分别指向前两个搜索。
