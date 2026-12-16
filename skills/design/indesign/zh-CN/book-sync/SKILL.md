---
name: indesign-book-sync
title: "书籍样式源、连续页码与 PDF 导出"
description: "用书籍中的样式源、文档顺序和页码规则管理多个 INDD 文件。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["书籍", "INDB", "同步选项", "书籍页码编号选项"]
sources:
  - title: "创建和保存书籍文件"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/create-and-manage-book-files/create-save-book-files.html"
  - title: "同步书籍文档"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/create-and-manage-book-files/sync-documents-books.html"
  - title: "更改页面和章节编号格式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/page-numbers-chapters-and-sections/change-number-formatting.html"
  - title: "关闭书籍的自动页面编号"
    url: "https://helpx.adobe.com/cn/indesign/desktop/create-and-organize-pages/page-numbers-chapters-and-sections/manage-book-page-numbering.html"
  - title: "打印或导出书籍文件"
    url: "https://helpx.adobe.com/cn/indesign/desktop/print/print-production-and-file-creation/print-or-export-book-files.html"
---

# 书籍样式源、连续页码与 PDF 导出

`.indb` 保存有序的文档列表。每个 `.indd` 仍有各自的页面、定义和链接。

1. **顺序**　执行 `文件 > 新建 > 书籍` 并保存。在书籍面板点加号添加文档，拖动行调整顺序。单击某文档左侧方框指定样式源。

2. **同步**　在**同步选项**中包含相关字符样式和色板。同步书籍会替换同名定义、添加缺失定义，也可只同步所选文档。同步主页可能影响局部覆盖。

![样式源 · 一个 INDD 提供定义 · 书籍顺序 · 连续页码合并输出为一个 PDF](./assets/book-sync.svg)

3. **分页**　后续文档在 `版面 > 页码和章节选项` 设为自动页码。书籍页码编号选项可指定下一页、下一奇数页或下一偶数页。调整顺序后执行**更新编号 > 更新所有编号**。

4. **导出**　同步后保存已打开的文档。取消所有行的选择即可**将书籍导出为 PDF**。选中部分行时命令变为将选定文档导出为 PDF。
