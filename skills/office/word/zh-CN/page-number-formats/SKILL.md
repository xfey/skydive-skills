---
name: word-page-number-formats
title: "页码格式、重新编号与节内总页数"
description: "按节切换数字格式和起始页码，选择本节或全文的页数作为分母。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["设置页码格式", "起始页码", "PAGE", "SECTIONPAGES", "NUMPAGES"]
sources:
  - title: "在文档的后面开始页码编号 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/start-page-numbering-later-in-your-document"
  - title: "向 Word for Mac 中的不同分区添加不同的页码或编号格式 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/word/add-different-page-numbers-or-number-formats-to-different-sections-in-word-for-mac"
  - title: "How can I get a different header/footer on the second page?"
    url: "https://www.addbalance.com/word/headersfooters.htm"
---

# 页码格式、重新编号与节内总页数

**PAGE 域**读取当前节的编号设置。页脚内容即使相连，编号也可以重新起算。

1. 在编号变化处选`布局 > 分隔符 > 分节符 > 下一页`。打开页脚，用`插入 > 页码`放入动态页码。

2. 选**页码 > 设置页码格式**（Mac 可在**页码**对话框点**格式**）。前置部分选 `i, ii, iii`，下一节选 `1, 2, 3`。

![前置两页后，第 2 节从 1 开始](./assets/page-number-formats.svg)

3. 选**起始页码** 1 或**续前节**。**首页不同**配合空首页页脚可隐藏首个页码，但该页仍计数。

4. 本节页数用 `{ PAGE } / { SECTIONPAGES }`，全文页数用 `NUMPAGES`。每对域括号按 `⌘F9`（`Ctrl+F9`）插入，再按 `F9`。
