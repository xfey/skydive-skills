---
name: power-bi-numeric-range
title: "数值范围参数与假设分析度量值"
description: "生成可选数列，将当前选值传给度量值。"
app: power-bi
app_name: "Microsoft Power BI Desktop"
app_version: "2026"
category: data
lang: zh-CN
os: [windows]
tags: ["假设分析", "数值范围", "SELECTEDVALUE"]
sources:
  - title: "创建和使用参数以可视化 Power BI Desktop 中的变量 | Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/power-bi/transform-model/desktop-what-if"
---

# 数值范围参数与假设分析度量值

独立参数表通过 DAX 改变计算，无需通过关系筛选事实行。

1. 打开**建模 → 新建参数 → 数值范围**。为 `Rate` 选择**十进制数**，**最小值** `0`、**最大值** `0.50`、**增量** `0.05`。

2. 勾选**将切片器添加到此页面**。创建后得到一张含 11 个可选值的表和一个读取当前选值的度量值。

![比例与对应倍数](./assets/controls.svg)

3. 使用生成的度量值，或定义 `Chosen = SELECTEDVALUE(Rate[Rate], 0)`。没有唯一值时返回 0。

4. 基于已有的 `[Base]` 建立 `Adjusted = [Base] * (1 + [Chosen])`。选择值用百分比格式显示，无需再乘 100。

5. 超过 1,000 个不同值时 Power BI 会均匀采样。调大增量可保留每个需要的刻度。
