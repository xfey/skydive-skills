---
name: notion-document-import
title: "Markdown、HTML 与文件夹导入"
description: "文档导入将标记转换为可编辑区块，ZIP 可保留目录层级和本地资源。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["文本和 Markdown", "HTML", "ZIP"]
sources:
  - title: "将数据导入 Notion"
    url: "https://www.notion.com/zh-cn/help/import-data-into-notion"
---

# Markdown、HTML 与文件夹导入

文档导入将标记转换为可编辑区块，ZIP 可保留目录层级和本地资源。

1. 在桌面端或网页版选择 `设置 → 导入 → 文本和 Markdown`，选择一个或多个 `.md` 或 `.txt` 文件。

2. 标准标题、列表和代码块会转为原生区块。锚点链接及特定工具的扩展语法需另行重建。

3. 网页文档选 `设置 → 导入 → HTML`。将引用资源与 HTML 一起保存。深于三级的标题会降为三级。

![文本和 Markdown — 标题与列表 · HTML — 四级转三级 · ZIP — 嵌套页面](./assets/diagram.svg)

4. 将所在文件夹打包，保留相对路径。选 ZIP 导入方式以保留嵌套目录并带入本地图片。

5. 压缩包内的 HTML 和 Markdown 会生成页面，CSV 则生成数据库。复杂表格可把结构化数据单独存成 CSV。
