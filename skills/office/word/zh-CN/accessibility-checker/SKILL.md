---
name: word-accessibility-checker
title: "辅助功能检查器、标题顺序与替换文字"
description: "定位检查器报告的问题，修复标题结构、图片说明和表头语义。"
app: word
app_name: Microsoft Word
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: ["检查辅助功能", "替换文字", "标题样式", "标题行"]
sources:
  - title: "使 Word 文档便于残疾人士访问 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/accessibility/word/make-your-word-documents-accessible-to-people-with-disabilities"
  - title: "WebAIM: Microsoft Word - Creating Accessible Documents"
    url: "https://webaim.org/techniques/word/"
---

# 辅助功能检查器、标题顺序与替换文字

**辅助功能检查器**将问题关联到文档对象。它能识别缺少说明的图片，图片要传达的具体信息仍需由作者确定。

1. 选`审阅 > 检查辅助功能`。展开错误或警告，点具体项目跳转，窗格中可查看原因和建议操作。

2. 章节名称套用内置标题样式。在`视图 > 导航窗格`查看有无从标题 1 直接跳到标题 3 等意外越级。超链接显示文字应能说明目标。

![从检查结果定位到对象](./assets/accessibility-checker.svg)

3. 右键图片选**查看替换文字**或**编辑替换文字**，说明结论或用途。纯装饰对象勾选**标记为装饰性**，让屏幕阅读器跳过。

4. 为数据表明确标题行并选`表格布局 > 重复标题行`。拆开复杂的合并单元格，让每项数据对应明确的列标题。
