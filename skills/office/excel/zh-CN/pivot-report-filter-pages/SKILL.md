---
name: excel-pivot-report-filter-pages
title: "数据透视表：按报表筛选项拆分工作表"
description: "按筛选字段的项目批量生成同布局分表，区分刷新现有数据和新增工作表。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [数据透视表, 显示报表筛选页, 拆分工作表]
sources:
  - title: "筛选数据透视表中的数据 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/filter-data-in-a-pivottable"
  - title: "Excel 数据透视表教程：数据透视表 4 个区域及其变化规律 - 懒人Excel"
    url: "https://www.lanrenexcel.com/pivot-table-tutorial-4-area/"
---

# 数据透视表：按报表筛选项拆分工作表

**显示报表筛选页** 按报表筛选字段的每个项目分别建立透视表。使用普通数据透视表，项目名应简短、互不重复，并符合工作表命名规则。

1. 将 **组别** 放入 **筛选器**，**项目** 放入 **行**，**季度** 放入 **列**，**金额** 放入 **值** 并求和。

2. 将组别设为 **(全部)**，清除无关筛选。在 **值字段设置 > 数字格式** 中统一货币和小数位数。
3. 在透视表内单击，选 `数据透视表分析 > 选项 ▾ > 显示报表筛选页`，选择组别并确定。

![各工作表预选不同的筛选项](./assets/pivot-report-filter-pages.svg)

4. Excel 为每个项目创建一张工作表，自动选中对应组别。命令灰显时确认组别已放入 **筛选器**，且数据源为非 OLAP。

5. 数值变化后选 `数据 > 全部刷新`。新增组别需另建分表。各表共用数据源且可切换筛选，不能用于隔离访问权限。
