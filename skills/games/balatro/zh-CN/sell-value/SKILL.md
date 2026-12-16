---
name: balatro-sell-value
title: "售价、侠盗与节制"
description: "比较卖牌收入与损失的倍率，计算鸡蛋、礼品卡带来的变现收益。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["鸡蛋", "礼品卡", "侠盗", "节制"]
sources:
  - title: "Balatro Wiki · The Shop"
    url: "https://balatrowiki.org/w/The_Shop"
  - title: "Balatro Wiki · Gift Card"
    url: "https://balatrowiki.org/w/Gift_Card"
  - title: "Balatro Wiki · Swashbuckler"
    url: "https://balatrowiki.org/w/Swashbuckler"
---

# 售价、侠盗与节制

点击已持有的小丑牌或消耗牌看**出售**报价。点空白处保留，点出售则移除卡牌并获得标价金额。

- 一般售价为当前计算价格折半向下取整，最低 $1，再加累积的额外售价。折扣可降低基础售价。

- **鸡蛋**每回合末自身售价加 $3。**礼品卡**让所有小丑牌（含自身）及持有的消耗牌售价各加 $1。上涨部分不会直接变成现金。

![三张小丑牌 • 两种合计 · 鸡蛋 $14 · 礼品卡 $6 · 侠盗 $3 · 侠盗 → 14 + 6 → +20 倍率 · 节制 → 14 + 6 + 3 → $23](./assets/sell-value.svg)

- **侠盗**按其他小丑牌的售价总和加倍率。售价 $14 的鸡蛋与 $6 的礼品卡可提供 +20 倍率。消耗牌不参与。

- **节制**按全部小丑牌售价总和发钱，最多 $50，无需卖牌。侠盗自身和被削弱的小丑牌也计入。

- 卖掉高价小丑牌之前先用节制。之后卖掉 $14 的鸡蛋可一次拿到 $14，但在补齐前侠盗会少 14 倍率。
