---
name: acrobat-advanced-search
title: "跨文件夹全文搜索与 PDF 索引"
description: "限定高级搜索范围、导出命中项，区分内嵌索引和跨文档编录。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["高级搜索", "布尔查询", "嵌入索引", "PDX"]
sources:
  - title: "在 PDF 中搜索"
    url: "https://helpx.adobe.com/cn/acrobat/using/searching-pdfs.html"
  - title: "创建 PDF 索引"
    url: "https://helpx.adobe.com/cn/acrobat/using/creating-pdf-indexes.html"
---

# 跨文件夹全文搜索与 PDF 索引

限定高级搜索范围、导出命中项，区分内嵌索引和跨文档编录。

1. 按 `⇧⌘F`（Windows `Ctrl+Shift+F`）打开**高级搜索**。要搜索文件夹中的所有 PDF 文档，点**浏览位置**。`⌘F`（Windows `Ctrl+F`）在当前文件中查找。

2. 点**显示更多选项**，跨文件选精确短语、匹配所有单词或**布尔查询**，如 `(alpha OR beta) AND gamma`。按需包括注释或书签，可从结果列表保存为 PDF 或 CSV。

![当前 PDF → 嵌入索引 · 文件夹 → 所有 PDF · 编录 → PDX 与索引文件](./assets/advanced-search.svg)

3. 长文件选`所有工具 > 添加搜索索引 > 管理嵌入索引 > 嵌入索引`并保存 PDF。索引随副本携带，文字有改动后回到此处选**更新索引**。

4. 多文档用**编录全文索引 > 新建索引**，添加目录、排除子目录并**构建**。搜索时选**搜索范围 > 选择索引**添加 PDX。配套文件及相对路径需一并保留。
