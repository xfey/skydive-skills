---
name: acrobat-reading-order
title: "阅读顺序区域与伪像"
description: "拆分混合栏，重排页面区域，将装饰元素排除在朗读次序之外。"
app: acrobat
app_name: "Adobe Acrobat Pro"
app_version: "Continuous"
category: office
lang: zh-CN
os: [macos, windows]
tags: ["阅读顺序", "顺序面板", "伪像"]
sources:
  - title: "PDF 的“阅读顺序”工具 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/touch-reading-order-tool-pdfs.html"
  - title: "使用“内容”和“标签”面板编辑文档结构 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/editing-document-structure-content-tags.html"
  - title: "创建和验证 PDF 辅助工具 (Acrobat Pro)"
    url: "https://helpx.adobe.com/cn/acrobat/using/create-verify-pdf-accessibility.html"
---

# 阅读顺序区域与伪像

拆分混合栏，重排页面区域，将装饰元素排除在朗读次序之外。

1. 在单页视图打开`所有工具 > 为辅助功能做好准备 > 修复阅读顺序`。启用**显示页面内容组**与**页面内容顺序**。用区域编号找出误合并两栏的块。

2. 框选第一栏并点**文本/段落**，再单独标记第二栏。按住 Shift 单击可把遗漏内容加入选区。真正的标题按层次设**标题 1**或**标题 2**。

![区域 1 → 标题 · 区域 2 → 3 → 左栏到右栏 · 伪像 → 跳过装饰](./assets/reading-order.svg)

3. 点**显示顺序面板**，拖动区域到插入线。标题排在正文之前，读完一栏再接下一栏。同步检查标签树中的实际次序。

4. 选纯装饰线条或重复的版面装饰，点**背景/伪像**。它们保留在印刷页面并退出逻辑阅读顺序。有意义的图像保留为**插图**并加替代文本。
