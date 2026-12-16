---
name: balatro-scoring-order
title: "从牌型底分到最终得分"
description: "逐段追踪计分，判断重复触发能再次获得哪些加成。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["筹码", "倍率", "计分", "触发顺序"]
sources:
  - title: "Balatro Wiki · Activation sequence"
    url: "https://balatrowiki.org/w/Scoring"
  - title: "Balatro Wiki · Activation Type"
    url: "https://balatrowiki.org/w/Activation_Type"
---

# 从牌型底分到最终得分

点**出牌**后看左栏蓝色**筹码**与红色**倍率**。先取当前牌型等级的基础值。Boss 规则及出牌时触发的效果可在单牌计分前介入。

- **打出的牌**从左到右结算。每张计分牌先算点数筹码（2 至 10 按牌面，J/Q/K 为 10，A 为 11），再算增强、金色蜡封、版本，最后依次触发计分时生效的小丑牌。

- 先完成该牌的重复触发，再移到下一张。之后从左到右扫描**留在手中**的牌，每张先结算钢铁效果，再结算男爵等效果。

![1 级对子 • 两张 8 · 底分 10 × 2 → 打出 +16 26 × 2 → 钢铁 ×1.5 26 × 3 · 小丑牌 +4 26 × 7 → 最终得分 182](./assets/scoring-order.svg)

- **小丑牌区**再从左到右结算独立能力和版本。单牌计分时触发过的效果不会因扫到该小丑牌而自动重放。

- 天文台在小丑牌之后结算持有的对应星球牌。等离子牌组随后平衡筹码和倍率。最后筹码乘倍率，乘积向下取整。

- 两张普通 8 组成 1 级对子，手中留一张钢铁牌，另有一张 +4 倍率的小丑牌，得分为 (10 + 16) × (2 × 1.5 + 4) = **182**。
