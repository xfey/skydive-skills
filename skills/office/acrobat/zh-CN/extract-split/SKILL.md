---
name: acrobat-extract-split
title: "提取指定页面与拆分 PDF"
description: "按选区生成单份或逐页文件，也可按规则拆分整份文档。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["提取页面", "拆分", "顶层书签"]
sources:
  - title: "从 PDF 提取页面"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/organize-pages/extract-pages.html"
  - title: "拆分 PDF"
    url: "https://helpx.adobe.com/cn/acrobat/desktop/edit-documents/organize-pages/split-pdfs.html"
---

# 提取指定页面与拆分 PDF

按选区生成单份或逐页文件，也可按规则拆分整份文档。

1. 选`所有工具 > 组织页面`，按住 `⌘`（Windows `Ctrl`）点缩略图，或在**已选择页面**中输入范围。点**提取页面**。表单字段、注释及链接会随页提取，注意指向选区外的链接。

2. 两项均不选时，**提取**将选区复制到一份 PDF。**将页面提取为单独文件**会一页一份。**在提取后删除页面**单独决定是否从打开的原文档移除这些页。

![提取第 2–4 页 → 2 · 3 · 4 · 单独文件 → 2.pdf · 3.pdf · 4.pdf · 每两页拆分 → 1–2 / 3–4 / 5](./assets/extract-split.svg)

3. 整份处理用**拆分 > 拆分依据**。**页数**限制每份的最大页数，**文件大小**按 MB 设上限。单页本身过大时拆分无法细分该页。

4. **顶层书签**按第一级目标划分，嵌套条目不会增加分界。在**输出选项**指定文件夹和命名方式，点**拆分**或**拆分多个文件**。
