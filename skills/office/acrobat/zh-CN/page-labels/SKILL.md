---
name: acrobat-page-labels
title: "页面标签与分节重新编号"
description: "将缩略图位置映射为罗马数字、阿拉伯数字及章节前缀。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["页面标签", "罗马数字", "页码"]
sources:
  - title: "在 PDF 中重新编排页码"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/organize-pages/renumber-pages.html"
  - title: "为 PDF 添加页码"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/use-headers-and-footers/add-numbers.html"
---

# 页面标签与分节重新编号

将缩略图位置映射为罗马数字、阿拉伯数字及章节前缀。

1. 选`所有工具 > 组织页面 > 页面标签`，按位置指定前置页。选**开始新章节**、小写罗马数字样式，起始值填 1，即显示 i、ii、iii。

2. 为正文范围再选一次新章节，改为阿拉伯数字并从 1 开始。章节前缀需带分隔符，如 `A-`，只有数字递增。

![物理位置 → 1  2  3  4  5 · 第 3 页另起一节 → i  ii  1  2  3 · 前缀 A- → i  ii  A-1  A-2  A-3](./assets/page-labels.svg)

3. 插入页要接续上节时，选**将在前面部分使用的编号扩展到选定的页面**，沿用上一范围的样式和序号。

4. 标签影响导航与缩略图。要在纸面显示页码，选`编辑 > 页眉和页脚 > 添加 > 插入页码`，另设起始值。
