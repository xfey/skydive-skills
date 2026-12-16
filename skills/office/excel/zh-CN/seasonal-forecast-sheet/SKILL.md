---
name: excel-seasonal-forecast-sheet
title: "预测工作表：季节性、回测与 FORECAST.ETS"
description: "指定预测起止日期、季节周期和置信区间，留出历史数据检验预测偏差。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [预测工作表, FORECAST.ETS, 季节性, 置信区间]
sources:
  - title: "在 Excel for Windows 中创建预测 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/create-a-forecast-in-excel-for-windows"
  - title: "FORECAST.ETS 函数 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/functions/forecast-ets-function"
---

# 预测工作表：季节性、回测与 FORECAST.ETS

预测工作表需要等间隔时间轴。A2:A37 放连续 36 个月的月初日期，B2:B37 放相应观测值。缺失记录与实际观测值为零含义不同。

1. Windows 选中两列含标题的数据，点 `数据 > 预测工作表`，选折线图。

2. 展开 **选项**。**预测起始日期** 设为 A35 对应日期，留出最后三个月，**预测结束日期** 设为 A37 对应日期。
3. 在 **季节性** 下选 **手动设置**，填 12 表示一年一个周期。**置信区间** 保持 95%，点 **创建**。

![前 33 个月拟合，后 3 个月检验](./assets/seasonal-forecast-sheet.svg)

4. 将最后三个月实际值与预测值对照。Mac 和 Windows 均可在 C35 输入 `=FORECAST.ETS(A35,$B$2:$B$34,$A$2:$A$34,12)`，填至 C37 做同样的回测。

5. 正式预测时用全部历史值重建预测表，或从 A38 续填未来日期，将公式的两段训练区域都延长至第 37 行。区间越宽，不确定性越大。
