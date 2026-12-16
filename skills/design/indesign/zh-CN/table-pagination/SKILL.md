---
name: indesign-table-pagination
title: "重复表头表尾与表格行接排"
description: "在串接框架中重复表头与表尾，控制完整表体行的起排位置。"
app: indesign
app_name: "Adobe InDesign"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["表头行", "表尾行", "与下一行接排", "起始行"]
sources:
  - title: "将表拆分到几个框架中"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-tables-and-data/format-tables/break-tables-across-frames.html"
  - title: "将内容、页眉和题注添加到表"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-tables-and-data/create-tables/add-content-to-a-table.html"
  - title: "定义并应用表和单元格样式"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-tables-and-data/table-and-cell-styles/table-and-cell-styles.html"
  - title: "调整表格中的行、列和单元格"
    url: "https://helpx.adobe.com/cn/indesign/desktop/add-tables-and-data/format-tables/resize-columns-rows-and-tables.html"
---

# 重复表头表尾与表格行接排

InDesign 自动保持单行完整，表格通过串接框架在行与行之间换栏或换页。

1. **区域**　用文字工具选中顶部各行，执行 `表 > 转换行 > 作为表头`。选底部各行后用同一菜单的“作为表尾”。编辑原始行即可更新重复副本。

2. **重复**　在 `表 > 表选项 > 表头和表尾` 选择每个文本栏、每框架一次或每页一次。跳过第一行可省略首处表头，跳过最后一行可省略末处表尾。

![首框架 · 表头与第 1 至 2 行 · 下一框架 · 表头在第 3 至 4 行上方重复](./assets/table-pagination.svg)

3. **行接排**　打开 `表 > 单元格选项 > 行与列`。在需要成对排列的首行勾选**与下一行接排**。起始行可指定从下一框架或下一栏开始。

4. **溢流**　将出端口串接到下一框架。扣除重复行后，超出剩余整栏高度的单行无法拆开。需缩减内容或增加栏高。固定行高可能使单元格溢流，最小行高允许自动增高。
