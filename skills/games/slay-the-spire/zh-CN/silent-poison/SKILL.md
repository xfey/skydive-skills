---
name: slay-the-spire-silent-poison
title: "静默猎手的中毒、小刀与减攻"
description: "比较中毒斩杀、逐张出牌的代价和单回合降力量收益。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["静默猎手", "中毒", "催化剂", "小刀", "尖啸"]
sources:
  - {title: "Slay the Spire Wiki · Poison", url: "https://slay-the-spire.fandom.com/wiki/Poison"}
  - {title: "Slay the Spire Wiki · Catalyst", url: "https://slay-the-spire.fandom.com/wiki/Catalyst"}
  - {title: "Slay the Spire Wiki · Shiv", url: "https://slay-the-spire.fandom.com/wiki/Shiv"}
  - {title: "Slay the Spire Wiki · Piercing Wail", url: "https://slay-the-spire.fandom.com/wiki/Piercing_Wail"}
  - {title: "Slay the Spire Wiki · Time Eater", url: "https://slay-the-spire.fandom.com/wiki/Time_Eater"}
---

# 静默猎手的中毒、小刀与减攻

查看敌人血条下的绿色中毒层数。敌方回合开始时无视格挡失去等量生命，随后中毒减一。若因此死亡就无法行动。

- **催化剂**使当前中毒翻倍，升级后三倍，然后消耗。先叠毒再放大。人工制品能挡住新增层数，也能挡住催化剂的增量。

- **小刀**是零费消耗攻击牌。刀刃之舞生成三张，升级后四张。预留手牌空位，出牌计数还要单算生成它们的技能牌。

![中毒 8 层 · 催化剂+ 8 × 3 = 24 · 敌方回合开始 失去 24 生命 · 剩余 23 层](./assets/silent-poison.svg)

- 时间扭曲为 9/12 时，刀刃之舞加两张小刀就会到十二并结束回合。对心脏每张牌都触发死亡律动，连打前先叠格挡。

- 中和施加一回合虚弱，升级后两回合。**尖啸**本回合让全体敌人失去 6 力量，升级后 8。优先对准多段攻击，注意人工制品。

- 面对无其他修正的 8 × 4，基础尖啸生效后变为 2 × 4。避开心脏强化回合，否则它可能先清掉负力量再恢复力量。
