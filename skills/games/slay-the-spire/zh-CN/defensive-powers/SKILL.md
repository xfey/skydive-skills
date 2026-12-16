---
name: slay-the-spire-defensive-powers
title: "无实体、缓冲与反伤"
description: "逐段处理多次攻击、反伤与回合结束时的护甲。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["无实体", "缓冲", "荆棘", "金属化"]
sources:
  - title: "Slay the Spire Wiki · Intangible"
    url: "https://slay-the-spire.fandom.com/wiki/Intangible"
  - title: "Slay the Spire Wiki · Buffer"
    url: "https://slay-the-spire.fandom.com/wiki/Buffer"
  - title: "Slay the Spire Wiki · Plated Armor"
    url: "https://slay-the-spire.fandom.com/wiki/Plated_Armor"
  - title: "Slay the Spire Wiki · Thorns"
    url: "https://slay-the-spire.fandom.com/wiki/Thorns"
---

# 无实体、缓冲与反伤

查看防守方血条下的状态。**无实体**使每次正数伤害或生命损失最多为 1。九段攻击仍可能打掉九点生命。

- 格挡抵消经过限制后的每段伤害。有无实体和 2 点格挡时，三次 9 点攻击只有最后 1 点会扣到生命。

- 每层**缓冲**防止一次生命损失。完全格挡时不消耗。漏掉的小额伤害或主动失去生命可能在重击前用掉缓冲。

![来袭 9 × 3 · 无实体 1 × 3 · 格挡 2 还会失去 1 生命 · 缓冲 1 生命损失为 0 · 荆棘 3 反击 3 × 3 · 金属化 回合结束获得格挡](./assets/defensive-powers.svg)

- **荆棘**按攻击段数反击，即使完全格挡也触发。三段攻击打在 3 荆棘上，全部结算会反伤 9 点。中毒与充能球伤害不会触发。

- **金属化**在持有者回合结束时提供等量格挡，受击不会降低层数。

- **多层护甲**也在回合结束提供格挡，但每次受到未被格挡的攻击伤害会失去一层。挡住小额首击也能保护今后的格挡。
