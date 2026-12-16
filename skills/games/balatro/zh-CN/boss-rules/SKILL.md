---
name: balatro-boss-rules
title: "Boss 牌型限制与分数门槛"
description: "应对眼睛、嘴巴、灵媒和针的出牌限制，估算围墙所需分数。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["眼睛", "嘴巴", "灵媒", "针"]
sources:
  - title: "Balatro Wiki · Blinds and Antes"
    url: "https://balatrowiki.org/w/Blinds_and_Antes"
  - title: "Balatro Wiki · The Eye"
    url: "https://balatrowiki.org/w/The_Eye"
  - title: "Balatro Wiki · The Mouth"
    url: "https://balatrowiki.org/w/The_Mouth"
---

# Boss 牌型限制与分数门槛

看左上角规则，再选牌看牌型。违规出牌仍可能扣一次出牌且得 **0 分**，须在点出牌前取消错误选择。

- **眼睛**要求本回合每种牌型最多一次。一对 9 和一对 K 都算对子。可预留两对、葫芦等不同牌型。

- **嘴巴**锁定本回合首次打出的牌型。先出容易重复的得分牌型。多带一张同点数可能把合规的对子变成违规的三条。

![第一手为对子 • 第二手判定 · Boss · 对子 · 两对 · 眼睛 · 违规 · 允许 · 嘴巴 · 允许 · 违规 · 灵媒 · 打出 5 张 · 打出 5 张](./assets/boss-rules.svg)

- **灵媒**要求恰好打出五张。对子带三张无关牌即可，通常只计对子。手牌上限低于五张时可能需要提前重掷 Boss。

- **针**只给一次出牌，目标等于小盲注。先用弃牌找牌，黄昏在唯一的一手就能生效。窃贼可在选盲注时以弃牌次数换更多出牌。

- **围墙**要求底注基础值的四倍。将分差除以剩余出牌次数估算每手平均需求。迎战时卖掉摔跤手能解除 Boss 效果。
