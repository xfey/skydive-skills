---
name: slay-the-spire-corrupt-heart
title: "腐化之心的伤害上限与死亡律动"
description: "追踪每张牌的伤害、坚不可摧余量和反复出现的双攻击周期。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["腐化之心", "死亡律动", "坚不可摧"]
sources:
  - title: "Slay the Spire Wiki · Corrupt Heart"
    url: "https://slay-the-spire.fandom.com/wiki/Corrupt_Heart"
  - title: "Slay the Spire Wiki · Piercing Wail"
    url: "https://slay-the-spire.fandom.com/wiki/Piercing_Wail"
  - title: "Slay the Spire Wiki · Act 4"
    url: "https://slay-the-spire.fandom.com/wiki/Act_4"
---

# 腐化之心的伤害上限与死亡律动

悬停查看心脏血条下的**死亡律动**和**坚不可摧**。初始每出一张牌受 1 点伤害，每回合伤害上限 300。进阶 19 起改为 2 和 200。

- 格挡可抵消死亡律动。每张 2 点时打六张会在敌方攻击前带来 12 点伤害。零费牌和复制打出都计入，直接用药不触发出牌反伤。

- 坚不可摧计算所有伤害和生命损失。剩余额度 35 时，80 点攻击最多扣 35 生命。归零后可转向防御或强化，等待上限刷新。

![第 1 回合 负面效果 · 第 2–3 回合 两种攻击 · 第 4 回合 强化 · 第 5–6 回合 两种攻击 · 第 7 回合 强化](./assets/corrupt-heart.svg)

- 首回合依次施加两层易伤、虚弱和脆弱，并将晕眩、黏液、伤口、灼伤、虚空洗入抽牌堆。一层人工制品可先挡易伤。

- 接下来两回合各有一次重击和一次连击，顺序随机。基础值为 40 和 2 × 12，进阶 4 起为 45 和 2 × 15。降力量对准连击回合。

- 第四回合起每三回合清除负力量并强化。第一次增加人工制品，第二次加强死亡律动。临时降力量应留到它攻击时使用。
