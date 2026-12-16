---
name: excel-waterfall-profit-bridge
title: "瀑布图：增减项、中间汇总与连接线"
description: "将指定数据点设为汇总，使小计和总计从零轴起算，保留中间变动柱。"
app: excel
app_name: Microsoft Excel
app_version: Microsoft 365
category: office
lang: zh-CN
os: [macos, windows]
tags: [瀑布图, 设为汇总, 连接线, 累计变动]
sources:
  - title: "创建瀑布图 | Microsoft Support"
    url: "https://support.microsoft.com/zh-cn/excel/create-a-waterfall-chart"
---

# 瀑布图：增减项、中间汇总与连接线

**瀑布图** 默认将数据点视为带符号的变动值。A2:A7 依次填期初、变动甲、变动乙、小计、变动丙、期末，A:B 表头为项目、数值。

1. B2:B4 依次填 100、40、-20。B5 输入 `=SUM(B2:B4)`，B6 填 -10，B7 输入 `=B5+B6`，避免重复累加小计。

2. 选 A1:B7，点 `插入 > 插入瀑布图或股价图 > 瀑布图`。Mac 在插入选项卡的瀑布图图库中选 **瀑布图**。
3. 单击柱形选中系列，再单击一次只选该数据点。右键首个数据点，选 **设为汇总**，也可在 **设置数据点格式** 窗格设置。

![汇总柱从零起，变动柱首尾相接](./assets/waterfall-profit-bridge.svg)

4. 对小计和期末重复操作，使其从零起算。三项带正负号的变动保持悬浮。

5. 在 **设置数据系列格式** 中切换 **显示连接线**。连接线标明相邻柱间的累计水平，示例中最后一项变动从 120 降到 110。
