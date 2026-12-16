---
name: excel-data-model-relationships
title: "数据模型：一对多关系与多表数据透视表"
description: "在 Windows 版中关联外键与唯一主键，跨表拖放字段并识别未匹配记录。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [windows]
tags: [数据模型, 关系, 数据透视表, 外键]
sources:
  - title: "在 Excel 中创建两个表之间的关系 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/create-a-relationship-between-tables-in-excel"
  - title: "PowerPivot - 概述和学习 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/power-pivot-overview-and-learning"
---

# 数据模型：一对多关系与多表数据透视表

关系把唯一键所在表的筛选传递到对应明细。Windows 版示例用 **维表**（编号、组别）和 **明细**（关联编号、金额）。Mac 可先在 Power Query 合并查询并展开组别，再建普通透视表。

1. 保证 **维表[编号]** 唯一且非空。两列键使用相同类型，有前导零时两边都保留为文本。

2. 选 `数据 > 关系 > 新建`。**表** 选明细，**列(外部)** 选关联编号。
3. **相关表** 选维表，**相关列(主)** 选编号。确定并关闭 **管理关系**。

![一个主键匹配多个外键](./assets/model.svg)

4. 选 `插入 > 数据透视表 ▾ > 来自数据模型`。在 **全部** 中将维表的组别拖到 **行**，明细表的金额拖到 **值** 并求和。

5. 空白组可能包含未匹配的键。每行重复总计时，检查关系是否有效，以及组别字段是否来自维表。

![按关联字段汇总时，未匹配的行归入空白组](./assets/data-model-relationships.svg)
