---
name: pages-chart-data
title: "图表序列、共享 X 值与参照线"
description: "编辑内嵌数据网格，区分成对观测值与分类序列。"
app: pages
app_name: "Apple Pages"
app_version: "15+"
category: office
lang: zh-CN
os: [macos]
tags: ["编辑图表数据", "共享 X 值", "参照线", "趋势线"]
sources:
  - title: "在 Mac 上的 Pages 文稿中添加或删除图表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tanb07e899b3/15.2/mac/1.0"
  - title: "在 Mac 上的 Pages 文稿中修改图表数据 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tana5ac9c5ea/mac"
  - title: "在 Mac 上的 Pages 文稿中添加图例、网格线和其他标记 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/pages/tan8ba5fdcfa/15.2/mac/1.0"
---

# 图表序列、共享 X 值与参照线

编辑内嵌数据网格，区分成对观测值与分类序列。

1. 使用工具栏的`插入图表 > 二维图表`。选中图表，点按“编辑图表数据”，在图表自身的数据编辑器中替换示例标签和数值。

2. 右上角的行列按钮可切换把哪一维作为序列。在下一空行或空列输入数据可添加序列。图例显示生成的名称。

3. 散点由 X 和 Y 坐标确定。多组 Y 值在相同 X 位置测得时，启用“共享 X 值”。取消勾选后各组分别使用一对 X、Y 值。

![类别（按行或列），散点图（X 和 Y），气泡图（X、Y 与大小）](./assets/diagram.svg)

4. 气泡图需要第三个数值表示气泡大小。修改此值可改变大小，同时保持气泡中心坐标不变。

5. 在支持的图表中打开`格式 > 坐标轴 > 值 > 参照线`。可添加最多五条参照线，表示平均值或中值等。拟合曲线使用“序列 > 趋势线”，可选择显示方程和 R²。
