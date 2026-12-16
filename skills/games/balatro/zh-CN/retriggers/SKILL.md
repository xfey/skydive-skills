---
name: balatro-retriggers
title: "逐张计算重复触发"
description: "先相加各来源的额外次数，再按触发次数连乘玻璃牌、照片或钢铁牌。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["重复触发", "喜与悲", "黄昏", "苏打水"]
sources:
  - title: "Balatro Wiki · Activation sequence"
    url: "https://balatrowiki.org/w/Scoring"
  - title: "Balatro Wiki · Red Seal"
    url: "https://balatrowiki.org/w/Red_Seal"
  - title: "Balatro Wiki · Hanging Chad"
    url: "https://balatrowiki.org/w/Hanging_Chad"
---

# 逐张计算重复触发

**逐张牌**计算。首次算 1，红色蜡封再加 1，再加符合条件的小丑牌提供的次数。各重复触发来源不会相互触发。

- **喜与悲**让每张计分人物牌多触发 1 次。**未断选票**只让首张计分牌多触发 2 次。同时满足两者的红色蜡封 K 共触发 1 + 1 + 1 + 2 = 5 次。

- 每次重算点数筹码、适用的修饰效果及单牌计分小丑牌。若该牌也是照片对应的首张人物牌，五次翻倍共 ×32，另有 50 点数筹码。

![首张计分 K • 红色蜡封与两张小丑牌 · 首次 1 · 红色蜡封 +1 · 喜与悲 +1 · 未断选票 +2 · 触发 5 次 → 10 × 5 筹码 → 照片 ×32](./assets/retriggers.svg)

- **黄昏**在出牌前剩余次数为 1 时让每张计分牌多触发 1 次，提前获胜不算。**苏打水**在接下来的十手让每张计分牌多触发 1 次。

- 留手牌单独计算**哑剧演员**和红色蜡封。兼具两者的钢铁牌提供 ×1.5³ = ×3.375。打出时的重复触发不计入这里。

- 牌型底分、独立小丑牌加成与玻璃牌计分后的碎裂判定均在重复序列之外。
