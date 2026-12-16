---
name: numbers-mixed-axis
title: "混合图与双轴图"
description: "组合柱形与折线，为单位不同的序列分别设置标度。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["混合图", "双轴图", "序列", "坐标轴标度"]
sources:
  - title: "在 Mac 上的 Numbers 表格中更改图表的类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tane43b4e3z/mac"
  - title: "在 Mac 上的 Numbers 表格中更改条形、扇区等的外观 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tand0842863c/mac"
  - title: "在 Mac 上的 Numbers 表格中添加图例、网格线和其他标记 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-a-legend-gridlines-and-other-markings-tan7b4b0c56/15.4/mac/1.0"
---

# 混合图与双轴图

组合柱形与折线，为单位不同的序列分别设置标度。

1. 选择一列类别及两个数值序列。插入二维图表，从边栏底部的`格式 > 图表 > 图表类型`选取混合图或双轴图。

2. 若多个序列共用数值标度但图形不同，可用混合图。选择一个数据序列，在**序列**中将其显示为柱形或折线。

3. 数量和百分比共用类别时可用双轴图。分别选择各序列，先确认对应的数值轴，再设置数字格式。

![类别 → A · B · C → 共用 X · 柱形 → 200 · 400 · 300 → 左轴 · 折线 → 2% · 5% · 4% → 右轴](./assets/diagram.svg)

4. 在`格式 > 坐标轴`中依次选择左右数值轴，分别设置标度与轴名称。折线与柱形相交时，二者的位置依据不同标度。

5. 双轴图不提供参照线。若要标示固定阈值，可添加一列重复的阈值，在相应标度上将其绘为折线。
