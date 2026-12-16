---
name: ga4-custom-metrics
title: "自定义指标与衡量单位"
description: "按统一单位汇总数值型事件参数，并设置数据访问限制。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["事件与字段", "自定义指标", "创建自定义指标"]
sources:
  - title: "创建自定义指标"
    url: "https://support.google.com/analytics/answer/14239619?hl=zh-Hans"
  - title: "自定义维度和指标简介"
    url: "https://support.google.com/analytics/answer/10075209?hl=zh-Hans"
---

# 自定义指标与衡量单位

**管理 → 数据显示 → 自定义设置 → 自定义指标 → 创建自定义指标**

1. 在**调试视图**中检查事件。发送数值如 `wait_seconds=12`。类别和数字形式的标识符适合用维度。

2. 填写**指标名称**、说明以及准确的**事件参数**。保存后无法更换参数键。自定义指标采用事件级范围。

3. 按发送值选择**衡量单位**，例如秒或毫秒。发送前统一单位。不同事件的同名参数会汇总到一起。

![事件甲 → wait_seconds → 12 · 事件乙 → wait_seconds → 18 · 合计 → 秒 → 30](./assets/custom-metrics.svg)

4. 若选**币种**，在**数据类型**中按含义选择费用或收入，使对应数据限制适用于该指标。点**保存**。

5. 24 至 48 小时后打开**探索 → 指标 → + → 自定义**，导入指标并放入**值**。按事件名称拆分，检查是否混入无关事件。
