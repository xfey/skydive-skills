---
name: acrobat-named-destinations
title: "链接矩形与命名目标"
description: "把可点击区域或外部网址指向另一份 PDF 中的命名视图。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["链接", "目标", "跳至页面视图", "nameddest"]
sources:
  - title: "向 PDF 添加链接"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/use-links-and-attachments/link-web-pages.html"
  - title: "管理链接目标"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/use-links-and-attachments/manage-destinations.html"
  - title: "创建打开 PDF 文件并跳转到特定页面的 URL"
    url: "https://helpx.adobe.com/cn/acrobat/kb/link-html-pdf-page-acrobat.html"
---

# 链接矩形与命名目标

把可点击区域或外部网址指向另一份 PDF 中的命名视图。

1. 在目标 PDF 选`视图 > 显示/隐藏 > 侧面板 > 目标`（Windows 从**菜单**进入）。定位页面并设倍率，点**创建新目标**，命名为 `Summary`，保存。

2. 在来源文档的**编辑 > 添加内容**选`更多 > 链接 > 添加或编辑链接`。拖出热区，用**链接类型**和**高亮样式**设置边框与点击反馈，可叠在已有图文上。

![链接矩形 → 跳至页面视图 · 命名视图 → Summary · 网址片段 → #nameddest=Summary](./assets/named-destinations.svg)

3. 选**跳至页面视图 > 下一步**，切换到目标 PDF，双击命名条目，若有提示则点**设置链接**。网址选**打开网页**，**自定义链接**可设其他操作。

4. 支持该参数的阅读器可在 HTTPS 的 PDF 网址后加 `#nameddest=Summary`。Adobe 还提供了简写 `#Summary`。`#page=4` 按物理位置跳转。更新视图时先定位，再右键条目选**设置目标**，保留原名称。
