---
name: indesign-idml-exchange
title: "IDML 交换与旧版 InDesign 兼容"
description: "为旧版导出可编辑标记文件，重建原生文档并定位转换差异。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["IDML", "INDD", "向后兼容", "打包"]
sources:
  - title: "无法在早期版本中打开文档"
    url: "https://helpx.adobe.com/cn/indesign/desktop/troubleshoot/file-and-output-issues/cant-open-in-previous-versions.html"
  - title: "存储文档"
    url: "https://helpx.adobe.com/cn/indesign/desktop/save-export-and-publish/save-and-export/save-documents.html"
  - title: "打包 InDesign 文件以便输出"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/preflight/package-files-for-output.html"
---

# IDML 交换与旧版 InDesign 兼容

INDD 受版本限制。IDML 以 XML 描述文档结构，可由 InDesign CS4 及更高版本读取。

1. **导出**　保存源 INDD。按 `⌘E`（`Ctrl+E`）执行 `文件 > 导出`，选择 **InDesign CS4 或更高版本 (IDML)**，将 `.idml` 与原生文件一同保存。

2. **依赖文件**　外部链接和字体仍是必需资源。用 `文件 > 打包`，启用包含 IDML、复制关联图形及包含 PDF（打印），一并保留资源和外观参照。

![格式交换 · 新版 INDD → 可编辑标记文件 · 旧版打开 · 读取 IDML 并另存原生副本](./assets/idml-exchange.svg)

3. **重建**　在接收版本中执行 `文件 > 打开` 并选择 IDML。用另存为创建该版本的新 INDD。原始文档仍保留新版专有功能。

4. **差异**　在预检中处理缺失字体和链接。对照印刷 PDF 查看总页数、溢流和行末断点。旧版不支持的效果、交互对象或排字设置可能被简化或省略。
