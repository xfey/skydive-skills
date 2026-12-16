---
name: miro-csv-export
title: "便签、卡片与表格的 CSV 导出"
description: "把选中的文字和标签导出为扁平列表，或单独导出表格保留行列结构。"
app: miro
app_name: "Miro"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["CSV", "筛选便签", "白板文本列表", "表格行列"]
sources:
  - title: "How to export your board"
    url: "https://help.miro.com/hc/en-us/articles/360017572754-How-to-export-your-board"
  - title: "Working with objects"
    url: "https://help.miro.com/hc/en-us/articles/360017730953-Working-with-objects"
  - title: "Toolbars"
    url: "https://help.miro.com/hc/en-us/articles/360017730553-Toolbars"
---

# 便签、卡片与表格的 CSV 导出

把选中的文字和标签导出为扁平列表，或单独导出表格保留行列结构。

1. 在 Chrome、Safari、Firefox 或桌面客户端中按 `V` 框选。混合选区可用 `Filter` 只保留便签，排除标题和形状。

2. 在选区点 `… → Export to CSV`。要导出区域内的文字可直接选画框，按住 `Shift` 可选择不连续对象。

3. 白板导出的字段依次包括文字、卡片描述或网址、便签或卡片标签。画布相对位置、编组及连线关系不会保留。

![筛选便签 · 白板文本列表 · 表格行列](./assets/diagram.svg)

4. 要保留表格行列，单选表格本身 → `… → Export to CSV`。独立导出表格能保留结构，不能用行序推断画布坐标。

5. 要导出整板文字，选 `Main menu → Board → Export → Export to spreadsheet (CSV)`。除便签和卡片外还包括文本框与形状，评论除外。
