---
name: indesign-table-styles
title: "文本转表格、表样式与交替填充"
description: "用分隔符划分单元格，将分区样式与交替行列图案配合使用。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["将文本转换为表格", "表样式", "单元格样式", "交替填充"]
sources:
  - title: "创建和导入表格"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-tables-and-data/create-tables/create-and-import-tables.html"
  - title: "定义并应用表和单元格样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-tables-and-data/table-and-cell-styles/table-and-cell-styles.html"
  - title: "添加交替描边和填充"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-tables-and-data/strokes-and-fills/add-alternating-strokes-fills.html"
  - title: "覆盖表格样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-tables-and-data/table-and-cell-styles/override-table-style.html"
---

# 文本转表格、表样式与交替填充

表样式按区域分配单元格样式。单元格样式还可指定内部文字的段落样式。

1. **转换**　选中分隔文本，执行 `表格 > 将文本转换为表格`。列分隔符选制表符，行分隔符选段落。两者相同时应指定列数。

2. **单元格定义**　在 `窗口 > 样式 > 单元格样式` 分别指定段落样式、内边距、描边和填充。需要保留表格底纹的区域应忽略单元格填充。

![分隔文本 · 制表符分列 · 套用表样式 · 表头单元格与表体隔行底纹](./assets/table-styles.svg)

3. **映射**　在 `窗口 > 样式 > 表样式` 新建表样式。为表头行、表尾行、表体行及边列指定单元格样式。将插入点放入表格后应用。

4. **图案**　在 `表格 > 表格选项 > 交替填充` 将首组与后续组行数均设为 1，得到隔行底纹。交替行线和交替列线独立控制线条。清除遮盖图案的局部优先选项。
