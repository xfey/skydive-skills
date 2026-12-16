---
name: ga4-ecommerce-purchases
title: "电子商务购买与商品件数"
description: "区分商品浏览、加购、购买件数和交易笔数。"
app: ga4
app_name: "Google Analytics 4"
app_version: "GA4"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["标准报告", "创收", "电子商务购买"]
sources:
  - title: "[GA4]“电子商务购买”报告"
    url: "https://support.google.com/analytics/answer/12924131?hl=zh-Hans"
  - title: "“生命周期”集合"
    url: "https://support.google.com/analytics/answer/12924233?hl=zh-Hans"
---

# 电子商务购买与商品件数

**报告 → 创收 → 电子商务购买**

1. 首列选择**商品名称**或**商品 ID**。用 ID 拆分同名但规格不同的商品。

2. 比较**查看过的商品数**、**加入购物车的商品数**和**已购买的商品数**。这些指标按件计，同一商品买两件可计两次。

3. 点 **+** 添加商品品牌或类别。**商品收入**根据商品价格和数量计算，不包含订单层面的运费和税费。

![view_item → items 数组 → 浏览商品 · add_to_cart → quantity = 2 → 加购两件 · purchase → quantity = 2 → 一笔交易](./assets/ecommerce-purchases.svg)

4. 无数据时在调试视图检查 `view_item`、`add_to_cart` 和 `purchase`。各事件均需提供 `items` 条目，保持商品标识一致。

5. 要看订单数，打开**创收 → 交易**检查 `transaction_id`。要按顺序查看各阶段用户流失，打开**购买历程**。
