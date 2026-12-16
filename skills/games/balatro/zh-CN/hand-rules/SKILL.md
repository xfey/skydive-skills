---
name: balatro-hand-rules
title: "改变牌型判定的小丑牌"
description: "区分飞溅扩大的计分范围与四指、捷径、模糊小丑改变的牌型条件。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["四指", "捷径", "飞溅", "模糊小丑"]
sources:
  - title: "Balatro Wiki · Four Fingers"
    url: "https://balatrowiki.org/w/Four_Fingers"
  - title: "Balatro Wiki · Shortcut"
    url: "https://balatrowiki.org/w/Shortcut"
  - title: "Balatro Wiki · Poker hands"
    url: "https://balatrowiki.org/w/Poker_hands"
---

# 改变牌型判定的小丑牌

选牌后看蓝红数值上方的牌型。牌型决定底分，只有计分牌才能触发计分时生效的能力。

- **飞溅**让所有打出的牌计分。对子带三张杂牌仍取对子底分，杂牌也能贡献筹码和计分效果。

- **四指**让四张牌也能组成顺子或同花。五张中，组成顺子的四张与组成同花的四张可以不同，仍能判为同花顺。

![四指 • 同花顺的两组判定 · 牌面 · 2♠ · 3♠ · 4♦ · 5♠ · 10♠ · 顺子 · 2 · 3 · 4 · 5 · — · 同花 · ♠ · ♠ · — · ♠ · ♠](./assets/hand-rules.svg)

- **捷径**允许相邻点数差 1 或 2，可多次跳点，如 2–4–5–7–9。所需张数不变，也不能跨过 A 首尾相接。

- **模糊小丑**把红桃与方片视作同花色，梅花与黑桃同理。高对比度配色不改变分组。万能牌可充当任意花色。

- 被削弱的普通牌仍可凑牌型，但不加筹码，也不触发计分效果。被削弱的万能牌只认原花色。
