---
name: acrobat-comment-data
title: "用 FDF 和 XFDF 交换注释"
description: "将全部批注或所选子集迁移到同一版本的 PDF。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["注释", "导入数据文件", "FDF", "XFDF"]
sources:
  - title: "查看注释"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/share-and-review-documents/manage-reviews/view-comments.html"
  - title: "查找注释"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/share-and-review-documents/manage-reviews/find-comments.html"
---

# 用 FDF 和 XFDF 交换注释

将全部批注或所选子集迁移到同一版本的 PDF。

1. 在`注释 > 选项 > 导出所有注释到数据文件`导出整组批注。只需部分讨论时，按住 `⌘`（Windows `Ctrl`）点选条目，选**导出选定注释到数据文件**。

2. 格式可选时，**FDF** 为 Acrobat 表单数据格式，**XFDF** 为 XML 表示。文件包含批注记录和位置信息，底层 PDF 需另行提供。

![审阅 PDF → 页面和注释 · FDF / XFDF → 注释数据 · 同版 PDF → 按坐标还原](./assets/comment-data.svg)

3. 在 Acrobat 打开对应 PDF，选**注释 > 选项 > 导入数据文件**，选中并打开数据文件。“准备表单”中的同类命令针对字段值。

4. 展开导入的讨论串，点列表项定位标记。增页或改动页面框可能使按坐标定位的注释错位。保存接收方 PDF 以保留合并结果。
