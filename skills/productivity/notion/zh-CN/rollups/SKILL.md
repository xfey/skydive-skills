---
name: notion-rollups
title: "汇总输入、计数、百分比与范围"
description: "每个汇总沿一个关联读取一个属性，再为每个源页面独立计算。"
app: notion
app_name: "Notion"
app_version: "2026"
category: productivity
lang: zh-CN
os: [macos, windows]
tags: ["汇总", "关联", "计算", "求和"]
sources:
  - title: "关系与汇总"
    url: "https://www.notion.com/zh-cn/help/relations-and-rollups"
---

# 汇总输入、计数、百分比与范围

每个汇总沿一个关联读取一个属性，再为每个源页面独立计算。

1. 创建并填写 `关联`。添加 `汇总` 属性，依次选择关联、目标属性和计算方式。

2. `显示原始值` 保留源值，`显示唯一值` 合并重复项。汇总前可先查看原始值以定位空项。

3. `计数全部` 统计关联页数，`计数非空值` 统计已填写项。四项中填了三项时，`非空值百分比` 为 75%。

![关联 — 3 个关联页面 · 属性 — 2、3、4 · 计算 — 求和 = 9](./assets/diagram.svg)

4. 数字属性选 `求和` 计算总数，选 `范围` 计算最大值减最小值。日期可选 `最早日期`、`最晚日期` 或 `日期范围`。

5. 汇总不能直接汇总另一个汇总属性。若要跨源记录合计，可在数字汇总列选择 `计算 → 求和`。
