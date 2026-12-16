---
name: numbers-pivot-filters
title: "透视过滤与最高、最低群组"
description: "过滤字段成员，在分组后单独提取排名靠前或靠后的合计。"
app: numbers
app_name: "Apple Numbers"
app_version: "14.4+"
category: office
lang: zh-CN
os: [macos]
tags: ["快速过滤", "群组排序方式", "前 N 项", "后 N 项"]
sources:
  - title: "在 Mac 上的 Numbers 表格中过滤数据 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan28bd63a8a/mac"
  - title: "在 Mac 上的 Numbers 表格中更改数据透视表数据排序、成组的方式等 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tan60cc92dcc/mac"
  - title: "在 Mac 上的 Numbers 表格中创建表格快照 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/numbers/tandce4782b0/mac"
---

# 透视过滤与最高、最低群组

过滤字段成员，在分组后单独提取排名靠前或靠后的合计。

1. 选择数据透视表的表头单元格、行或列。打开引用标签箭头，选取**快速过滤**，逐个显示或隐藏行列群组。

2. 用`整理 > 过滤 > 添加过滤条件`创建基于字段的规则。选择字段和条件。**过滤**与**透视选项**各有独立标签。

3. 从顶部菜单选取**匹配所有过滤条件**或**匹配任意过滤条件**。关闭**过滤**可恢复所有成员并保留已设条件。

![群组 → A · B · C → 20 · 50 · 30 · 前两项 → B · C → 50 · 30 · 后两项 → A · C → 20 · 30](./assets/diagram.svg)

4. 要找最高或最低群组，打开`透视选项 > 行 > 编辑详细信息 > 群组排序方式`。选择汇总度量，找最高值用降序，找最低值用升序。

5. 在**快速过滤**中保留前 N 个群组名称，或拷贝其可见结果。此名单固定不变。刷新后清除名单并重新排名，才能纳入新进入前列的群组。
