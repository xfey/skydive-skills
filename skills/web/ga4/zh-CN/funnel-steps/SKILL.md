---
name: ga4-funnel-steps
title: "漏斗入口与步骤顺序"
description: "区分开放入口、相邻事件与限时推进。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["探索", "步骤", "修改"]
sources:
  - title: "漏斗探索"
    url: "https://support.google.com/analytics/answer/9327974?hl=zh-Hans"
---

# 漏斗入口与步骤顺序

**探索 → 漏斗探索 → 标签设置 → 步骤 → 修改**

1. 命名第一步，添加事件或维度条件。一步内用“且”表示同时满足，用“或”指定备选条件。

2. 逐次点**添加步骤**，最多十步。**间接后跟**允许穿插其他事件，**直接后跟**要求下一条记录立即匹配。

3. 在步骤衔接处用**不超过**限制与上一步的时间差。检查预览并**应用**。

![步骤 A → view_item → 封闭漏斗入口 · 步骤 B → add_to_cart → 开放时也可进入 · 步骤 C → purchase → 从 B 按序推进](./assets/funnel-steps.svg)

4. 关闭**设为开放漏斗**即为封闭漏斗。从 B 开始的访客需稍后从 A 进入，才会从 A 起按顺序计数。

5. 开启后允许从后续步骤进入。进入后若从 A 跳过 B 到 C，序列仍会中断。开放漏斗的 B 步人数可能超过 A 步。
