---
name: excel-dependent-dropdowns
title: "数据验证：用溢出引用建立联动下拉列表"
description: "用 SORT、UNIQUE、FILTER 生成两级序列来源，借助 XMATCH 检出已失效的选择。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [动态数组, FILTER, UNIQUE, SORT, 数据验证, 二级联动下拉菜单]
sources:
  - title: "创建下拉列表 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/get-started/create-a-drop-down-list"
  - title: "动态数组公式和溢出的数组行为 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/dynamic-array-formulas-and-spilled-array-behavior"
  - title: "Dynamic array formulas in Excel | Exceljet"
    url: "https://exceljet.net/articles/dynamic-array-formulas-in-excel"
  - title: "How to Create Dynamic Dependent Drop-Down Lists in Excel | Leila Gharani"
    url: "https://www.xelplus.com/excel-dynamic-dependent-drop-down-lists-exclude-blanks/"
---

# 数据验证：用溢出引用建立联动下拉列表

**序列** 验证的来源可引用溢出区域。A2:B100 存放父项和子项，E2、F2 为两级选择单元格。表格外的 H2:I100 留给两个溢出公式。

1. **H2** 输入 `=SORT(UNIQUE(FILTER(A2:A100,A2:A100<>"")))`。类别去空、去重、排序后向下溢出。出现 `#SPILL!` 时，清空挡住结果的单元格或取消合并。
2. 选 **E2**，打开 `数据 > 数据验证 > 设置`。**允许** 选 **序列**（部分版本显示 **列表**），**来源** 填 `=$H$2#`，勾选 **提供下拉箭头**，选一个类别。`#` 引用整个溢出区域，选项数量随结果变化。

![重复类别合并为两个选项，H2 是溢出起点](./assets/spill.svg)

3. **I2** 输入 `=SORT(UNIQUE(FILTER(B2:B100,(A2:A100=E2)*(B2:B100<>""),"")))`，只保留所选类别下非空的子项。
4. 给 **F2** 同样设置 **序列**，来源填 `=$I$2#`。在 **出错警告**（或 **错误警报**）中启用警告，样式选 **停止**，阻止手动键入无效子项。
5. 切换 **E2** 后，**F2** 的旧值仍会保留。**G2** 输入 `=IF(AND(F2<>"",ISNA(XMATCH(F2,I2#))),"请重选子项","")`，旧子项不在新列表时就会出现提示。

![父项变化后子项列表更新，F2 旧值仍需检验](./assets/dependent.svg)
