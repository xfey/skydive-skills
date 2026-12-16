---
name: excel-consolidate-by-label
title: "合并计算：按首行与最左列跨表汇总"
description: "按标签匹配顺序不同的区域，区分静态汇总、源数据链接和同位置求和。"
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

# 合并计算：按首行与最左列跨表汇总

**合并计算** 默认按位置合并，勾选标签后按名称匹配。源甲、源乙两张表的 A1:C3 均为左上角留空、首行放列标题、首列放行标签。

1. 在单独的 **汇总** 工作表中选 **A1**，右侧和下方留空。选 `数据 > 合并计算`，**函数** 选 **求和**。Windows 也可按 **Alt+Q** 搜索 `合并计算`。
2. 在 **引用位置** 选取 `源甲!$A$1:$C$3`，连同两组标签一起选中，点 **添加**。再添加 `源乙!$A$1:$C$3`。**所有引用位置** 中应有两个区域，均不含原表的合计行列。

![标签相同即可匹配，行列顺序可以不同](./assets/sources.svg)

3. 在 **标签位置** 下同时勾选 **首行** 和 **最左列**。Excel 按行列标签匹配，位置可以不同。名称写法不一致会另起一行或一列。
4. 不勾选 **创建指向源数据的链接** 时生成静态结果。需更新时在原位置重新执行合并计算。同名标签对应的数值汇入同一项。
5. 若希望明细随源数据变化，点确定前勾选 **创建指向源数据的链接**。点分级显示的 **+** 展开明细。源区域扩大后，先删除旧引用再添加扩大的区域，避免重复计算。

![按标签匹配后跨区域求和](./assets/summary.svg)

若 Mac 版没有 **合并计算** 命令，把源甲表的两组标签复制到汇总表。在 B2 输入下式，向右、向下填充至 C3。MATCH 在各自的源表中精确查找类别和月份，两张表都要有相应标签。

`=INDEX(源甲!$B$2:$C$3,MATCH($A2,源甲!$A$2:$A$3,0),MATCH(B$1,源甲!$B$1:$C$1,0))+INDEX(源乙!$B$2:$C$3,MATCH($A2,源乙!$A$2:$A$3,0),MATCH(B$1,源乙!$B$1:$C$1,0))`

只有各表布局一致时，才可用 `=SUM(源甲:源乙!B2)` 汇总从源甲到源乙所有工作表的 B2。把汇总表放在这组标签之外。
