---
name: notion-csv-merge
title: "导入 CSV、列映射与合并行为"
description: "CSV 每行生成一个页面，每列对应一个属性。两种导入路径都会新增记录。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["UTF-8 CSV", "新数据库", "合并 CSV"]
sources:
  - title: "将数据导入 Notion"
    url: "https://www.notion.com/zh-cn/help/import-data-into-notion"
---

# 导入 CSV、列映射与合并行为

CSV 每行生成一个页面，每列对应一个属性。两种导入路径都会新增记录。

1. 使用 UTF-8 文件，首行放表头，日期按 `MM/DD/YYYY` 排列。免费版单文件上限 5 MB，付费版 50 MB。

2. 选 `设置 → 导入 → CSV` 或输入 `/csv`。上传文件，选择新建数据库和位置，再把各列映射到属性。

3. 要追加到已有库，打开整页数据库 → `••• → 合并 CSV`。让表头与现有属性名完全一致，逐列核对映射。

![UTF-8 CSV — 数据行与表头 · 新数据库 — 新建属性 · 合并 CSV — 追加记录](./assets/diagram.svg)

4. 即使标题相同，合并也会新增行。导入前从文件排除已有记录可避免重复。混合值或带前导零的编码可映射为文本。

5. 新建导入无法还原关联、公式或汇总。合并到已有数据库时可将列映射到现有关联属性。
