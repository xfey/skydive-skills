---
name: excel-power-query-unpivot-append
title: "用 Power Query 逆透视月份列并追加分店数据"
description: "将两家分店的月度宽表转为分店、货号、月份、金额四列明细，新增月份后可刷新。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [Power Query, 逆透视其他列, 追加查询, 数据清洗, 全部刷新]
sources:
  - title: "逆透视列 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/unpivot-columns-power-query"
  - title: "追加查询 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/append-queries-power-query"
  - title: "在 Excel for Mac 中导入和形状数据 (Power Query) | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/import-and-shape-data-in-excel-for-mac-power-query"
  - title: "Unpivot Columns to Rows in Excel with Power Query | Leila Gharani"
    url: "https://www.xelplus.com/excel-powerquery-transpose-unpivot/"
  - title: "Power Query | Excel 复杂数据头疼？逆透视功能让你告别手动操作 | 哔哩哔哩"
    url: "https://www.bilibili.com/video/BV13ztmzgEAK/"
---

# 用 Power Query 逆透视月份列并追加分店数据

源工作簿里有 **东店**、**西店** 两张 Excel 表。前两列为 **分店、货号**，货号按文本存储。后面各列以 **2026-01** 等月份命名，去掉合计列。

1. 在报表工作簿中，Windows 选 `数据 > 获取数据 > 自文件 > 从 Excel 工作簿`。Mac 版 Microsoft 365 **16.69 及以上** 选 `数据 > 获取数据 (Power Query) > Excel 工作簿`。选源文件，若有 **选择多项** 则勾选，选中两张表后点 **转换数据**。若一次只能选一张表，可在编辑器中用 `开始 > 新建源` 导入另一张。
2. 分别处理两个查询。若自动转换类型后货号丢失前导零，在 **应用的步骤** 中删除该类型转换步骤。按住 **Shift** 选中 **分店、货号** 两列，选 `转换 > 数据类型 > 文本`，再选 `转换 > 逆透视列 ▾ > 逆透视其他列`。以后新增的月份列也会参与转换。

![分店和货号保持不变，每个月份列展开成一行](./assets/unpivot.svg)

3. 将 **属性** 改为 **月份**，类型选 **文本**。将 **值** 改为 **金额**，类型选 **小数**。逆透视会略过空值 null，保留数字 0。
4. 在东店查询中选 `开始 > 追加查询 ▾ > 将查询追加为新查询`，选 **两个表**，依次选东店、西店。追加按列名对齐。若多出一列金额且两列交错出现 null，检查列名是否一致。
5. 新查询命名为 **销售明细**，选 `开始 > 关闭并上载`（部分版本显示 **关闭并加载**）。在源表内增加月份列并保存源工作簿后，在报表中选 `数据 > 全部刷新`。

![东店与西店按列名纵向追加，列顺序不同也能对齐](./assets/append.svg)
