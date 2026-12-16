---
name: indesign-data-merge-layout
title: "单记录与多记录分页"
description: "分开设置记录范围与每页记录数，控制重复排列、间距和溢流报告。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["创建合并文档", "多记录布局", "行优先"]
sources:
  - title: "合并记录"
    url: "https://helpx.adobe.com/cn/indesign/desktop/automation-and-scripting/merge-data/merge-records.html"
  - title: "在目标文档中预览记录"
    url: "https://helpx.adobe.com/cn/indesign/desktop/automation-and-scripting/merge-data/preview-records-in-the-target-document.html"
  - title: "设置内容置入选项"
    url: "https://helpx.adobe.com/cn/indesign/desktop/automation-and-scripting/merge-data/set-content-placement-options.html"
---

# 单记录与多记录分页

合并可生成新的可编辑 INDD 或直接导出 PDF。两种方式都使用目标版面的记录排列规则。

1. **范围**　在 `窗口 > 实用程序 > 数据合并` 选**创建合并文档**。在记录中选所有记录、单个记录或范围，决定读取哪些源数据行。

2. **密度**　在每个文档页面的记录数选单个记录或多个记录。多记录排版用单页目标，只设计一个记录块。多页文档的文档页面上有字段，或多个主页上有字段，都会限制多记录合并。

![单个记录 · 四条记录 · 四页 · 多个记录 · 行优先 · 一页](./assets/data-merge-layout.svg)

3. **排列**　在多记录布局设边距、行距和栏距。行优先先横排，栏优先先竖排。可容纳数量取决于整个重复块的边界。

4. **输出**　启用预览多记录版面查看分页。开启溢流文本报告和图像缺失警告。单击确定生成新文档，或在面板菜单选导出为 PDF 直接输出。
