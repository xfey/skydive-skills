---
name: excel-consolidate-by-label
title: "按行列标签合并多张顺序不同的预算表"
description: "用合并计算按部门和月份匹配各工作表，按需保留汇总快照或建立源数据链接。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [合并计算, 多工作表汇总, 分类汇总, 源数据链接, 三维引用]
sources:
  - title: "对多个工作表中的数据进行合并 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/consolidate-data-in-multiple-worksheets"
  - title: "合并多个工作表的数据 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/combine-data-from-multiple-sheets"
  - title: "Two-way lookup with INDEX and MATCH - Excel formula | Exceljet"
    url: "https://exceljet.net/formulas/two-way-lookup-with-index-and-match"
---

# 按行列标签合并多张顺序不同的预算表

**东区** 和 **西区** 两张工作表都使用 **A1:C3**。A1 留空，首行是月份，首列是部门。西区表的部门和月份顺序都与东区相反。

1. 在单独的 **汇总** 工作表中选 **A1**，右侧和下方留空。选 `数据 > 合并计算`，**函数** 选 **求和**。Windows 也可按 **Alt+Q** 搜索 `合并计算`。
2. 在 **引用位置** 选取 `东区!$A$1:$C$3`，连同两组标签一起选中，点 **添加**。再添加 `西区!$A$1:$C$3`。**所有引用位置** 中应有两个区域，均不含原表的合计行列。

![东区和西区的一月运输部预算分别位于数据区的两个对角](./assets/sources.svg)

3. 在 **标签位置** 下同时勾选 **首行** 和 **最左列**。Excel 按月份和部门名称匹配，位置可以不同。名称写法不一致会另起一行或一列。
4. 要保留快照，取消勾选 **创建指向源数据的链接**，点 **确定**。一月运输部预算为 **40 + 15 = 55**。更新快照时，在原汇总区域左上角再次执行合并计算。
5. 若希望明细随源数据变化，点确定前勾选 **创建指向源数据的链接**。点分级显示的 **+** 展开明细。源区域扩大后，先删除旧引用再添加扩大的区域，避免重复计算。

![同时匹配首行和最左列后，运输部一月合计 55，二月合计 80](./assets/summary.svg)

若 Mac 版没有 **合并计算** 命令，把东区表的两组标签复制到汇总表。在 B2 输入下式，向右、向下填充至 C3。MATCH 在各自的源表中精确查找部门和月份，两张表都要有相应标签。

`=INDEX(东区!$B$2:$C$3,MATCH($A2,东区!$A$2:$A$3,0),MATCH(B$1,东区!$B$1:$C$1,0))+INDEX(西区!$B$2:$C$3,MATCH($A2,西区!$A$2:$A$3,0),MATCH(B$1,西区!$B$1:$C$1,0))`

只有各表布局一致时，才可用 `=SUM(东区:西区!B2)` 汇总从东区到西区所有工作表的 B2。把汇总表放在这组标签之外。
