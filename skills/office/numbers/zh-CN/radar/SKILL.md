---
name: numbers-radar
title: "雷达网格、射线与序列外框"
description: "将类别映射到射线，使用填充和描边比较重叠轮廓。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["雷达图", "网格形状", "射线"]
sources:
  - title: "在 Mac 上的 Numbers 表格中添加柱形图、条形图、折线图、面积图、饼图、圆环图和雷达图 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-column-bar-line-area-pie-donut-radar-tan727160fa/mac"
  - title: "在 Mac 上的 Numbers 表格中更改条形、扇区等的外观 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tand0842863c/mac"
  - title: "在 Mac 上的 Numbers 表格中添加图例、网格线和其他标记 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/add-a-legend-gridlines-and-other-markings-tan7b4b0c56/15.4/mac/1.0"
---

# 雷达网格、射线与序列外框

将类别映射到射线，使用填充和描边比较重叠轮廓。

1. 在工具栏的**图表 > 二维**中选择雷达图。点按**添加图表数据**，选取类别标签及可比较的数值序列，再点按**完成**。

2. 每个类别占一条射线。各序列应保持相同的类别顺序。若单位不同，先转换到统一标度再比较离中心的距离。

3. 打开`格式 > 图表 > 雷达图 > 网格形状`。直线形成多边形环，曲线形成圆环。

![类别 → A B C D E → 5 条射线 · 序列 1 → 4 2 5 3 2 → 填充 · 序列 2 → 2 4 3 2 5 → 描边](./assets/diagram.svg)

4. 在**样式**下为所有序列选择填充、描边或两者。填充区域互相遮挡时可只选描边。用**序列 > 数据符号**区分顶点。

5. 在`格式 > 坐标轴 > 类别`中调整**射线**和**扩展射线**。数值轴网格控制决定各环间距。
