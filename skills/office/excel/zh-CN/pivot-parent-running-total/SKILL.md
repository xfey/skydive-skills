---
name: excel-pivot-parent-running-total
title: "数据透视表值显示方式：父行汇总百分比与累计值"
description: "重复添加值字段，并排显示原值、父项占比和按基本字段计算的累计值。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [数据透视表, 值显示方式, 父行汇总百分比, 累计]
sources:
  - title: "在数据透视表值字段中显示不同的计算 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/show-different-calculations-in-pivottable-value-fields"
  - title: "Excel 数据透视表教程：数据透视表 4 个区域及其变化规律 - 懒人Excel"
    url: "https://www.lanrenexcel.com/pivot-table-tutorial-4-area/"
---

# 数据透视表值显示方式：父行汇总百分比与累计值

**值显示方式** 对汇总结果做二次计算，源数据保持不变。示例用组别、项目两级行字段，同一年内的月初日期作月份，金额作数值字段。

1. 选 `插入 > 数据透视表`。在 **行** 中先放组别再放项目，**列** 放月份。取消自动日期组合，按升序排列。

2. 将金额拖入 **值** 三次，都按 **求和** 汇总。让 **∑ 值** 位于 **列** 区月份下方。
3. 右键第二组数值，选 `值显示方式 > 父行汇总百分比`。Mac 若未列出，点 **更多选项**。

![占比以父项小计为分母，累计以月份为基本字段](./assets/pivot-parent-running-total.svg)

4. 第三组改选 `值显示方式 > 按某一字段汇总`，**基本字段** 选月份。各项目按月份的显示顺序累加。

5. 在 **值字段设置** 将副本改名为 **组内占比** 和 **累计值**。占比的分母是当月父项小计，累计值则按同一项目逐月相加。
