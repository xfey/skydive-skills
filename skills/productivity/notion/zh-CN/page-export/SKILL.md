---
name: notion-page-export
title: "Markdown 与 CSV、HTML 及 PDF 缩放导出"
description: "按用途选择可复用的结构化文件、供浏览的 HTML 或固定分页的 PDF。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["Markdown & CSV", "HTML", "PDF"]
sources:
  - title: "导出内容"
    url: "https://www.notion.com/zh-cn/help/export-your-content"
  - title: "关系与汇总"
    url: "https://www.notion.com/zh-cn/help/relations-and-rollups"
---

# Markdown 与 CSV、HTML 及 PDF 缩放导出

按用途选择可复用的结构化文件、供浏览的 HTML 或固定分页的 PDF。

1. 打开 `•••` 选择 `导出`，若菜单折叠则先打开 `更多`。格式选 `Markdown & CSV`。普通页面生成 Markdown，整页数据库生成 CSV，标注会用内嵌 HTML 表示。

2. 开启 `含子页面`，ZIP 中将包含独立页面文件。关联列导出为网址文本，仅靠文件不能还原关联。

3. 选 `HTML` 可配合本地资源浏览页面。包含子页面时各页生成独立 HTML。关闭 `为子页面创建文件夹` 可缩短 Windows 解压路径。

![Markdown & CSV — 页面与记录 · HTML — 嵌套文件 · PDF — 纸张与缩放](./assets/diagram.svg)

4. 导出 `PDF` 时在 `Page format` 选择纸张大小。调低 `Scale percent` 容纳宽表，调高则放大文字。用 `Include content` 选择包含的媒体。

5. 商业版与企业版可把各子页面导出为独立 PDF 并打包成 ZIP。导出保留的是当时所选内容的快照。
