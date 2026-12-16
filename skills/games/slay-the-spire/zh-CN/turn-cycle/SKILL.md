---
name: slay-the-spire-turn-cycle
title: "回合流程与自动结算"
description: "围绕结束回合，追踪能量回复、抽牌、手牌结算和敌方行动。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["能量", "抽牌", "结束回合"]
sources:
  - title: "Slay the Spire Wiki · Energy"
    url: "https://slay-the-spire.fandom.com/wiki/Energy"
  - title: "Slay the Spire Wiki · Retain"
    url: "https://slay-the-spire.fandom.com/wiki/Retain"
  - title: "Slay the Spire Wiki · Orbs"
    url: "https://slay-the-spire.fandom.com/wiki/Orbs"
---

# 回合流程与自动结算

回合开始效果结算后，查看左下角能量球和手牌。通常每回合**回复 3 点能量并抽 5 张牌**，开场遗物可改变首回合资源。

- 回合交替时常规格挡清零。回合开始触发的遗物、能力和充能球会在回复能量和抽牌前后排入结算队列。额外抽牌叠加在正常抽牌之上。

- 行动时按牌面费用消耗能量，完成指定目标和选牌。药水通常不耗能。冰淇淋能把未用完的能量留到下回合。

![开始 触发效果 · 回复 3 能量 · 抽牌 5 张 · 行动 出牌 · 结束 结算手牌 · 敌方 从左到右](./assets/turn-cycle.svg)

- 按 `E` **结束回合**后进入自动结算。金属化、回合结束时的充能球被动以及欧米伽等能力按说明触发。等离子球在回合开始时供能。

- 推算下回合手牌前，先计入灼伤、虚无消耗和保留选牌。普通剩牌进入弃牌堆，自动清理不会触发主动弃牌奖励。

- 存活敌人通常从左向右行动，中毒在各自行动前结算。前一个敌人的强化、负面效果或死亡可能改变后续行动。
