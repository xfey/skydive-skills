---
name: slay-the-spire-watcher-stances
title: "观者的姿态切换与能量时机"
description: "计算离开平静的能量、愤怒下的来袭伤害和十层真言的神格回合。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["观者", "平静", "愤怒", "神格", "真言"]
sources:
  - {title: "Slay the Spire Wiki · Calm", url: "https://slay-the-spire.fandom.com/wiki/Calm"}
  - {title: "Slay the Spire Wiki · Wrath", url: "https://slay-the-spire.fandom.com/wiki/Wrath"}
  - {title: "Slay the Spire Wiki · Divinity", url: "https://slay-the-spire.fandom.com/wiki/Divinity"}
  - {title: "Slay the Spire Wiki · Mantra", url: "https://slay-the-spire.fandom.com/wiki/Mantra"}
  - {title: "Slay the Spire Wiki · Eruption", url: "https://slay-the-spire.fandom.com/wiki/Eruption"}
---

# 观者的姿态切换与能量时机

查看观者身上的姿态特效与敌人头顶攻击数值。同时只能有一种姿态。直接切换时先离开原姿态，再进入新姿态。

- **平静**在离开时获得 2 能量。进入平静或重复进入均不会立即供能。警惕获得格挡并进入平静。

- **愤怒**使造成和受到的攻击伤害翻倍。暴怒先造成伤害再进入愤怒，结算后重看敌方意图。格挡和中毒保持原数值。

![平静 退出时 +2 能量 · 愤怒 攻击与受击 ×2 · 无姿态 正常攻防 · 神格 进入 +3 能量 · 攻击 ×3](./assets/watcher-stances.svg)

- 平静下有 3 能量，暴怒+ 花 1，再因离开平静得到 2，余 4。若敌人会存活，留出警惕或化拳为空等退姿态牌的费用。

- 达到 **10 层真言**时消耗十层，进入神格，获得 3 能量，造成的攻击伤害变为三倍。从平静切入共得 5 能量，多余真言保留。

- 神格在下回合开始时结束。愤怒和平静会一直持续到切换。敌人行动前回到无姿态即可解除愤怒的受击倍率。
