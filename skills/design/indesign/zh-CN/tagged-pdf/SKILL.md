---
name: indesign-tagged-pdf
title: "文章面板、导出标记与无障碍 PDF 阅读顺序"
description: "指定阅读顺序，映射段落语义并在导出带标签的 PDF 前添加替代文本。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["文章", "导出标记", "替代文本", "创建带标签的 PDF"]
sources:
  - title: "设置阅读顺序"
    url: "https://helpx.adobe.com/cn/indesign/desktop/interactive-elements-and-forms/forms-and-pdfs/set-reading-order.html"
  - title: "将样式映射到导出标签"
    url: "https://helpx.adobe.com/cn/indesign/desktop/format-and-style-text/text-styles/map-styles-to-export-tags.html"
  - title: "应用对象导出选项"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-graphics-and-media/manage-frames-and-objects/apply-object-export-options.html"
  - title: "使用标记创建无障碍 PDF"
    url: "https://helpx.adobe.com/cn/indesign/desktop/interactive-elements-and-forms/forms-and-pdfs/use-tags-for-accessible-pdfs.html"
---

# 文章面板、导出标记与无障碍 PDF 阅读顺序

文章顺序独立于对象的视觉位置和堆叠顺序，用于指定阅读次序。

1. **顺序**　选择对象，在 `窗口 > 文章` 面板新建文章。启用导出时包含。拖动项目安排阅读顺序。串接文章内部的文字按框架串接顺序读取。

2. **结构**　在文章面板菜单勾选**在已标记 PDF 中用于标记顺序**。编辑 `段落样式选项 > 导出标记 > PDF`，将标题层级映射为 H1、H2，正文映射为 P。

![页面版面 · 视觉位置与文章顺序 · PDF 标签顺序 · H1 → P → 带替代文本的图像](./assets/tagged-pdf.svg)

3. **图像**　选图形框架，打开 `对象 > 对象导出选项 > 替代文本`，选择自定义说明或 XMP 来源。在带标签的 PDF 中把装饰对象标记为工件，使其退出逻辑阅读顺序。

4. **导出**　在 `文件 > 导出 > Adobe PDF（打印）` 勾选创建带标签的 PDF。书签和超链接需另行启用。用 Acrobat 的标签面板查看导出后的标签层级与图像说明。
