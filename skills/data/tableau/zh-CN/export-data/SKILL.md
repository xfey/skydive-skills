---
name: tableau-export-data
title: "交叉表导出、视图数据与源 CSV"
description: "分别导出格式化矩阵、视图使用的数据或数据源中的全部记录。"
app: tableau
app_name: "Tableau Desktop"
app_version: "2025.3+"
category: data
lang: zh-CN
os: [macos, windows]
tags: ["交叉表", "CSV", "查看数据", "Excel"]
sources:
  - title: "Tableau · 导出数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/save_export_data.htm"
  - title: "Tableau · 查看基础数据"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/inspectdata_viewdata.htm"
  - title: "Tableau · Tableau 中的数据聚合"
    url: "https://help.tableau.com/current/pro/desktop/zh-cn/calculations_aggregation.htm"
---

# 交叉表导出、视图数据与源 CSV

导出命令决定是否保留标题与聚合，以及可导出的记录范围。

1. 用**工作表 → 导出 → 交叉表到 Excel**保留当前行列结构。Mac 上先保存文件再用 Excel 打开，Windows 会直接打开 Excel。

2. 剪贴板输出用**工作表 → 复制 → 交叉表**。度量按显示粒度输出。可增加维度或取消**分析 → 聚合度量**获得更细的明细。

![交叉表 · 查看数据 · 源 CSV](./assets/controls.svg)

3. **工作表 → 导出 → 数据**在 Mac 上将视图使用的数据写入 CSV，在 Windows 上写入 Access 数据库。选中标记后打开**查看数据**可检查相应明细。

4. 两平台导出全源 CSV 均可打开**数据源**页，选**数据 → 将数据导出到 CSV**。仅用于工作表的筛选器与交叉表布局不决定此文件的内容。
