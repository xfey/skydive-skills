---
name: slay-the-spire-card-rewards
title: "选牌奖励与稀有牌概率"
description: "比较普通、精英和首领奖励，估算隐藏的稀有牌概率修正。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["跳过", "稀有度", "卡牌奖励"]
sources:
  - title: "Slay the Spire Wiki · Card Rewards"
    url: "https://slay-the-spire.fandom.com/wiki/Card_Rewards"
  - title: "Slay the Spire Wiki · Cards"
    url: "https://slay-the-spire.fandom.com/wiki/Cards"
---

# 选牌奖励与稀有牌概率

点击战利品中的卡牌奖励。通常从三张不同的牌中选一张，也可点击下方**跳过**。先悬停读完效果，再点击领取。

- 灰色牌名条表示普通，蓝色表示罕见，金色表示稀有。每张牌的基础稀有率为**普通战斗 3%、精英 10%**。前两幕首领的卡牌奖励必为稀有。

- 隐藏修正初始为 −5 个百分点。每生成一张普通牌加 1 个百分点，上限 +40。罕见牌不改变修正，生成稀有牌重置为 −5。

![基础概率 普通 · 罕见 · 稀有 · 普通战斗 60% · 37% · 3% · 精英 50% · 40% · 10% · 首领 0% · 0% · 100% · 稀有修正 −5 至 +40 个百分点](./assets/card-rewards.svg)

- 修正为 −5 时，普通战斗首张稀有率为零，精英为 5%。逐张从左到右生成，跳过已经出现的稀有牌也无法保留原来的加成。

- 修正随卡牌奖励生成而变，在商店买牌不会累积。问号牌增加一个选项，破碎金冠减少两个。

- 前三幕普通与罕见奖励牌自然升级率依次为 0%、25%、50%。进阶 12 起减半，蛋类遗物可另行升级符合类型的新牌。
