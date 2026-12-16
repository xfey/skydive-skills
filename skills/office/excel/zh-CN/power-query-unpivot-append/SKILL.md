---
name: excel-power-query-unpivot-append
title: "Power Query：逆透视其他列与追加查询"
description: "保留标识列，将其余列的标题转为行值，再按列名对齐并追加查询。"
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

# Power Query：逆透视其他列与追加查询

**逆透视其他列** 保留选中的键列，其余列转换为属性和值。以源甲、源乙两张表为例，组别和编号是键，月份列标题是属性。先排除合计列。

1. 在报表工作簿中，Windows 选 `数据 > 获取数据 > 自文件 > 从 Excel 工作簿`。Mac 版 Microsoft 365 **16.69 及以上** 选 `数据 > 获取数据 (Power Query) > Excel 工作簿`。选源文件，若有 **选择多项** 则勾选，选中两张表后点 **转换数据**。若一次只能选一张表，可在编辑器中用 `开始 > 新建源` 导入另一张。
2. 分别处理两个查询。若自动转换类型后编号丢失前导零，在 **应用的步骤** 中删除该类型转换步骤。按住 **Shift** 选中 **组别、编号** 两列，选 `转换 > 数据类型 > 文本`，再选 `转换 > 逆透视列 ▾ > 逆透视其他列`。以后新增的月份列也会参与转换。

![组别和编号保持不变，每个月份列展开成一行](./assets/unpivot.svg)

3. 将 **属性** 改为 **月份**，类型选 **文本**。将 **值** 改为 **金额**，类型选 **小数**。逆透视会略过空值 null，保留数字 0。
4. 选 `开始 > 追加查询 ▾ > 将查询追加为新查询`。选 **两个表**，依次指定源甲、源乙。追加按列名对齐，缺少的字段填 `null`。选 **三个或更多表** 可调整多个输入的追加顺序。
5. 直接 **追加查询** 会修改当前查询，**将查询追加为新查询** 则保留两个原查询。选 `开始 > 关闭并上载`。修改源表后保存源文件，在目标工作簿选 `数据 > 全部刷新`。

![追加按列名对齐，列顺序可以不同](./assets/append.svg)
