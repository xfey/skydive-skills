---
name: balatro-shopping
title: "商店货架、购买与重掷"
description: "识别可刷新的货架、购买并使用选项以及逐次上涨的重掷费用。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["商店", "重掷", "购买", "下一回合"]
sources:
  - title: "Balatro Wiki · The Shop"
    url: "https://balatrowiki.org/w/The_Shop"
  - title: "Balatro Wiki · Controls"
    url: "https://balatrowiki.org/w/Controls"
---

# 商店货架、购买与重掷

**结算**后查看上层两张随机牌。悬停看价格和效果，点牌再点**购买**。小丑牌进入顶排，消耗牌存入右上方。

- 先看容量计数。可直接生效的消耗牌能点**购买并使用**。需要选中扑克牌的效果通常要等到有手牌时才能使用。

- 点左侧**重掷**替换上层牌并补上买空的位置。下层优惠券和两个补充包保持原样。想要的上层牌应先买下。

![商店 • 重掷影响范围 · 重掷 $5 上层 → 第 1 张 替换 → 第 2 张 替换 · 优惠券 保留 · 补充包 1 保留 · 补充包 2 保留 · $5 → $6 → $7 → 共 $18](./assets/shopping.svg)

- 默认费用为 **$5 → $6 → $7**，连掷三次共 $18。进入新商店时重置，以按钮显示的折扣或免费次数为准。

- 多次重掷让起价降到 $3，重掷加强版再降到 $1。混沌小丑每家商店提供一次免费重掷。

- **下一回合**会离开当前商店。下次进店补充包刷新，常规优惠券跟随底注，可跨商店保留。
