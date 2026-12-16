---
name: excel-power-pivot-margin-measure
title: "Power Pivot：用 DAX 度量值计算汇总比率"
description: "用 SUM 和 DIVIDE 按当前筛选上下文重算小计、总计和比率，处理零分母。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [windows]
tags: [Power Pivot, DAX, 度量值, DIVIDE, 汇总比率]
sources:
  - title: "PowerPivot 中的度量值 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/measures-in-power-pivot"
  - title: "在 Power Pivot 中创建度量值 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/create-a-measure-in-power-pivot"
  - title: "为 Excel 启动 Power Pivot 加载项 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/start-the-power-pivot-add-in-for-excel"
---

# Power Pivot：用 DAX 度量值计算汇总比率

度量值按各单元格的筛选上下文计算。Power Pivot 编辑器适用于 Windows 版。Mac 可在工作表中用两个透视表汇总值计算比率。

1. 如未显示选项卡，选 `文件 > 选项 > 加载项`，在 **管理** 选 **COM 加载项**，点 **转到**，勾选 **Microsoft Power Pivot for Excel**。

2. 选中含组别、基数、偏移的 Excel 表格 **数据集**，点 `Power Pivot > 添加到数据模型`，返回 Excel。
3. 选 `Power Pivot > 度量值 > 新建度量值`。表选数据集，名称填 **比率**。

![总计按汇总值相除，结果为 14%](./assets/power-pivot-margin-measure.svg)

4. 在 **公式** 输入 `=DIVIDE(SUM('数据集'[基数])-SUM('数据集'[偏移]),SUM('数据集'[基数]))`，格式选 **百分比**。分母为零时 DIVIDE 默认返回空白，可用第三个参数指定替代值。

5. 选 `插入 > 数据透视表 ▾ > 来自数据模型`。将组别放入 **行**，比率放入 **值**。总计按当前筛选范围重算。
