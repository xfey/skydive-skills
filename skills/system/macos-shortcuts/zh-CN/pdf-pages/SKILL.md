---
name: macos-shortcuts-pdf-pages
title: "制作 PDF、拆分页面与重组所选页"
description: "通过调整单页 PDF 列表控制页面顺序。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["将 PDF 拆分为页面", "从列表中获取项目", "制作 PDF"]
sources:
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "使用列表操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd4dcacc115/7.0/mac/26"
  - title: "共享操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdaf74d75a5/7.0/mac/26"
---

# 制作 PDF、拆分页面与重组所选页

通过调整单页 PDF 列表控制页面顺序。

1. 搜索**制作 PDF**，按阅读顺序传入图像、多信息文本或 PDF。展开卡片可调整可用的边距选项。

2. 对于现有文稿，添加**将 PDF 拆分为页面**。结果是由多个单页 PDF 组成的列表，可单独选取。

3. 用**从列表中获取项目**指定包含两端的范围以保留连续页。位置 1 表示实际首页，与印刷页码无关。

![将 PDF 拆分为页面 — 1   2   3   4 → 从列表中获取项目 — 2 … 3 → 制作 PDF — 共 2 页](./assets/diagram.svg)

4. 若需重排，每次都从最初的拆分结果按索引取页，再按目标顺序将记号放入**列表**的不同行。

5. 将重排后的列表交给循环外的一个**制作 PDF**，再将生成的文稿传给**存储文件**或**快速查看**。
