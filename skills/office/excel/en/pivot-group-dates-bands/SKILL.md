---
name: excel-pivot-group-dates-bands
title: "PivotTable grouping by date periods and numeric intervals"
description: "Combine date levels and define numeric start, end and interval settings on separate axes."
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: en
os: [macos, windows]
tags: [PivotTable, Group, quarters, bins, frequency]
sources:
  - title: "Group or ungroup data in a PivotTable | Microsoft Support"
    url: "https://support.microsoft.com/en-us/excel/get-started/group-or-ungroup-data-in-a-pivottable"
  - title: "Group Pivot Table Items in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/group-pivot-table-items.html"
  - title: "Excel 数据透视表教程：数据透视表 4 个区域及其变化规律 - 懒人Excel"
    url: "https://www.lanrenexcel.com/pivot-table-tutorial-4-area/"
---

# PivotTable grouping by date periods and numeric intervals

Grouping creates categories in a regular PivotTable. Use an ID, a date field and a numeric field. Blanks, text dates and errors can prevent grouping.

1. Choose `Insert > PivotTable`. Use an ordinary range or table and leave **Add this data to the Data Model** off on Windows.

2. Place Date in **Columns**, Value in **Rows** and ID in **Values**. Use `Value Field Settings > Summarize Values By > Count` for numeric IDs.
3. Right-click a date item and choose **Group**. If already grouped, **Ungroup** first. Under **By** select just **Years** and **Quarters** to keep different years apart.

![Group boundaries for whole numbers and calendar quarters](./assets/pivot-group-dates-bands.svg)

4. Right-click a numeric row label, choose **Group** and set **Starting at** 0, **Ending at** 299 and **By** 100.

5. The lower bound belongs to its group. With integer data, 100 starts the second band. To change the interval, right-click a label on that axis, **Ungroup** and regroup.
