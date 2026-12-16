---
name: acrobat-table-tags
title: "表格标签、表头范围与跨行跨列"
description: "修复行和单元格结构，让数据与相应表头保持关联。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["表编辑器", "表头单元格", "范围", "RowSpan", "ColSpan"]
sources:
  - title: "PDF 的“阅读顺序”工具 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/touch-reading-order-tool-pdfs.html"
  - title: "使用“内容”和“标签”面板编辑文档结构 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/editing-document-structure-content-tags.html"
  - title: "创建和验证 PDF 辅助工具 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/create-verify-pdf-accessibility.html"
---

# 表格标签、表头范围与跨行跨列

修复行和单元格结构，让数据与相应表头保持关联。

1. 打开`所有工具 > 为辅助功能做好准备 > 修复阅读顺序`，勾**显示表和插图**。表格被识别成零散段落时框选整表并点**表**，避免带入相邻图题。

2. 用**表编辑器**检查识别出的单元格边界。误合并时用“阅读顺序”逐格框选并点**单元格**。真正的合并表头应保持一格。

![Table → TR → 一个逻辑行 · TH → 列表头 · TD → 数据单元格](./assets/table-tags.svg)

3. 在表编辑器右键表头，打开**表单元格属性**。设为表头单元格，按用途将范围设为行或列。跨行或跨列数填实际覆盖的网格数。

4. 在**辅助工具标签**展开 Table > TR，依阅读顺序核对 TH 表头和 TD 数据。比较各行时计入跨格数。复杂表头需显式关联单元格 ID 并用屏幕阅读器复核。
