---
name: balatro-boss-resources
title: "Boss 对抽牌、等级与资金的影响"
description: "针对八类限制调整手牌张数、弃牌与消费，减少等级和资金损失。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["水", "巨蟒", "手臂", "公牛"]
sources:
  - title: "Balatro Wiki · Blinds and Antes"
    url: "https://balatrowiki.org/w/Blinds_and_Antes"
  - title: "Balatro Wiki · The Arm"
    url: "https://balatrowiki.org/w/The_Arm"
  - title: "Balatro Wiki · The Serpent"
    url: "https://balatrowiki.org/w/The_Serpent"
---

# Boss 对抽牌、等级与资金的影响

在购物时看**比赛信息 → 盲注**。遇到**水**时弃牌次数归零。可在对子旁夹带杂牌，消耗一次出牌换新牌。

- **镣铐**使手牌上限减一。**巨蟒**在每次出牌或弃牌后都补三张，前提是牌堆够。弃一张净增两张，弃五张净减两张。

- **钩子**每次出牌随机弃掉剩余手牌中的两张。需要计分的牌尽量当手打出。留手钢铁 K 可能在生效前被弃掉。

![巨蟒 • 初始八张手牌 · 弃 1 张 剩 7 张 → 补 3 张 7 + 3 → 手中 10 张 净增 2 · 弃 5 张 剩 3 张 → 补 3 张 3 + 3 → 手中 6 张 净减 2](./assets/boss-resources.svg)

- **手臂**在计分前让打出的牌型永久降一级，最低 1 级。减少出牌次数或用备用牌型保住主力等级。

- **燧石**分别将基础筹码和倍率减半并向上取整。1 级顺子从 15 × 2 开始，后续单牌和小丑牌加成仍取全值。

- **公牛**会在打出指定的最常用牌型时把资金归零。可提前消费或避开该牌型。**牙齿**每打出一张扣 $1，杂牌也算，尽量少带牌。
