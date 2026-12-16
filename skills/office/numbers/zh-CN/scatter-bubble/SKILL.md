---
name: numbers-scatter-bubble
title: "散点坐标、共享 X 值与气泡大小"
description: "分别指定数值坐标以及表示大小的第三个维度。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["散点图", "气泡图", "共享 X 值", "数据符号"]
sources:
  - title: "在 Mac 上的 Numbers 表格中添加散点图和气泡图 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-scatter-and-bubble-charts-tanfe5f394b/16.0/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中更改条形、扇区等的外观 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tand0842863c/mac"
  - title: "在 Mac 上的 Numbers 表格中更改图表文本和标签的外观 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tand8f630b4b/mac"
---

# 散点坐标、共享 X 值与气泡大小

分别指定数值坐标以及表示大小的第三个维度。

1. 点按工具栏中的**图表 > 二维图表**，选取散点图或气泡图。点按**添加图表数据**。绘制散点时先选数值 X，再选 Y。

2. 多个 Y 序列有相同 X 坐标时，在底部菜单选择**共享 X 值**。一列 X 即可供所有序列使用。

3. 观测位置各自独立时，取消勾选并为每个序列分别选择 X、Y 对。即使表格行距相同，X 方向的间距仍取决于数值差。

![散点图 → X · Y → 2 · 6 · 共享 X → X · Y₁ · Y₂ → 2 · 6 · 4 · 气泡图 → X · Y · Z → 2 · 6 · 9](./assets/diagram.svg)

4. 气泡图依次选择 X、Y 和大小 Z。只改变 Z 会改变气泡大小并保留圆心位置。共享 X 时，为每个序列提供 Y 列和大小列。

5. 点按**完成**。可重新打开**编辑数据引用**修正配对。散点序列可用`格式 > 序列 > 数据符号`区分重叠的序列。
