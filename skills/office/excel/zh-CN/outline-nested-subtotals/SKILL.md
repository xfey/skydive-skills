---
name: excel-outline-nested-subtotals
title: "分类汇总：嵌套分组与分级显示"
description: "按外层和内层键排序，保留已有分类汇总，按级别展开或移除汇总。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [分类汇总, 分级显示, 分组, 多级汇总]
sources:
  - title: "在工作表内的数据列表中插入分类汇总 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/insert-subtotals-in-a-list-of-data-in-a-worksheet"
  - title: "对数据透视表中的数据进行分组或取消分组 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/group-or-ungroup-data-in-a-pivottable"
---

# 分类汇总：嵌套分组与分级显示

**分类汇总** 在已排序字段的值切换处插入 SUBTOTAL 公式。使用包含组别、子组、金额的普通区域。Excel 表格内该命令不可用。

1. 在清单内点 `数据 > 排序`，先按组别排序，再 **添加条件** 按子组排序，使同组数据相邻。

2. 选 `数据 > 分类汇总`。**分类字段** 选组别，**汇总方式** 选求和，**选定汇总项** 勾选金额。
3. 保留 **汇总结果显示在数据下方**，确定。再次打开 **分类汇总**，分类字段改为子组。

![逐级展开组别与子组](./assets/outline-nested-subtotals.svg)

4. 第二次确定前取消 **替换当前分类汇总**，保留外层分组。若保持勾选，本次设置会覆盖原有分类汇总。

5. 点分级按钮 2 看外层汇总，3 看两级汇总，4 看全部明细。重新排序前选 `数据 > 分类汇总 > 全部删除`。
