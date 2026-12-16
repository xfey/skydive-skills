---
name: numbers-pivot-fields
title: "透视字段、嵌套与交换行列"
description: "将字段分配给行、列和值，更改多个数值字段的布局。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["透视选项", "行", "列", "值", "交换字段"]
sources:
  - title: "在 Mac 上的 Numbers 表格中添加和排列数据透视表数据 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tanab792c2e4/mac"
  - title: "Mac 上 Numbers 表格中的数据透视表介绍 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/intro-to-pivot-tables-tan7ce76e776/15.4/mac/1.0"
  - title: "在 Mac 上的 Numbers 表格中更改数据透视表数据排序、成组的方式等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan60cc92dcc/mac"
---

# 透视字段、嵌套与交换行列

将字段分配给行、列和值，更改多个数值字段的布局。

1. 选中数据透视表，打开`整理 > 透视选项`。勾选字段可自动放置。数字字段进入**值**，其他字段进入**行**或**列**。

2. 直接拖移字段可指定位置。将数字编码标识符放入**行**，即可按编码分组，避免对编码求和。

3. 顺序决定层级。把第二个字段拖到**行**中第一个字段下方形成嵌套。点按行或列旁的**更多操作 > 交换列和行字段**可对调方向。

![行 → 地区 → 类型 · 列 → 年份 → 2025 · 2026 · 值 → 总和 → 平均值](./assets/diagram.svg)

4. 有多个数值字段时，点按值旁的**更多操作**。选取**将值显示为行**可纵向堆叠，选取**将值显示为列**可横向并排。

5. 点按单个字段旁的**编辑详细信息**，再点按**删除**可移除该字段。清除分区会移除其中全部字段。两种操作都保留来源列。
