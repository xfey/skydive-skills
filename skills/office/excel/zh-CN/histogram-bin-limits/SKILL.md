---
name: excel-histogram-bin-limits
title: "直方图：箱宽度、下溢箱与溢出箱"
description: "设置固定区间和两端阈值，用边界值核对各箱的计数规则。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [直方图, 箱宽度, 异常值, 频数]
sources:
  - title: "创建直方图 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/create-a-histogram"
  - title: "Histogram in Excel - Made Simple"
    url: "https://www.excel-easy.com/examples/histogram.html"
---

# 直方图：箱宽度、下溢箱与溢出箱

直方图对原始数值分箱计数。边界示例使用 A2:A13 中的 5、8、10、12、15、18、19、20、23、26、30、55。

1. 选中原始观测值。点 `插入 > 插入统计图表 > 直方图`。Mac 在 `插入 > 统计图` 中选 **直方图**。

2. 右键横坐标轴，选 `设置坐标轴格式 > 坐标轴选项`。将 **箱宽度** 设为 10。
3. 勾选 **下溢箱** 并填 10，勾选 **溢出箱** 并填 30。第一档含 10，最后一档仅含大于 30 的值。

![溢出箱只包含大于 30 的数值](./assets/histogram-bin-limits.svg)

4. 用 `=COUNTIFS(A2:A13,">10",A2:A13,"<=20")` 复核第二档。该区间含 20、不含 10，计数为 5。

5. **箱数量** 会按数据范围调整宽度。跨样本比较时，用相同的 **箱宽度** 和上下阈值固定分箱边界。柱高表示频数。
