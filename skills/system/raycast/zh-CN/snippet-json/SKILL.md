---
name: raycast-snippet-json
title: "用 JSON 迁移片段库"
description: "用可编辑文件保留名称、正文和触发词，处理导入时的关键词冲突。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Import Snippets", "Export Snippets", "JSON", "Keyword", "剪贴与片段"]
sources:
  - title: "Snippets · Raycast Manual"
    url: "https://manual.raycast.com/snippets"
  - title: "Import & Export · Raycast Manual"
    url: "https://manual.raycast.com/import-export"
---

# 用 JSON 迁移片段库

用可编辑文件保留名称、正文和触发词，处理导入时的关键词冲突。

1. 运行 **Export Snippets** 保存 `.json`，文件内容为明文。若需要加密备份，用 **Export Settings & Data** 生成 `.rayconfig`。

2. 即使只有一个片段，最外层也用数组。每个对象必填 `name` 和 `text`，需要自动展开时再加 `keyword`。

3. 包含触发词的最简示例为 `[{"name":"Stamp","text":"{date}","keyword":";;dt"}]`。

![name → 必填，检索名称 · text → 必填，替换正文 · keyword → 可选，自动展开触发词](./assets/diagram.svg)

4. 在 JSON 字符串里用 `\n` 表示换行。占位符内部的引号要转义，例如 `"text":"{argument name=\"city\"}"`。

5. 运行 **Import Snippets**，选文件，核对预览后确认。文件若无法选中，检查后缀和 JSON 结构。

6. 查看导入摘要中跳过的项目和已占用的关键词。在 **Search Snippets** 找到新条目，必要时改用空闲的 **Keyword**。
