---
name: balatro-hand-ranks
title: "九种常规牌型"
description: "判断参与计分的牌、1 级底分与多种牌型同时成立时的优先级。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["牌型", "顺子", "同花", "葫芦"]
sources:
  - title: "Balatro Wiki · Poker hands"
    url: "https://balatrowiki.org/w/Poker_hands"
  - title: "Balatro Wiki · Playing cards"
    url: "https://balatrowiki.org/w/Playing_cards"
---

# 九种常规牌型

点选至多五张牌。即使低阶牌型等级更高，左栏也会取**成立的最高阶牌型**。下列数值为加单牌筹码前的 1 级筹码 × 倍率。

- **高牌**只计最高一张。**对子、三条、四条**分别计同点数的两、三、四张。附带的杂牌通常不计分。

- **两对**要有两组不同点数的对子。**葫芦**要三张同点数加另一点数的对子。四张同点数不能拆成两对。

![1 级底分 • 逐行从低到高 · 高牌 5 × 1 · 对子 10 × 2 · 两对 20 × 2 · 三条 30 × 3 · 顺子 30 × 4 · 同花 35 × 4 · 葫芦 40 × 4 · 四条 60 × 7 · 同花顺 100 × 8](./assets/hand-ranks.svg)

- **顺子**要五个连续点数。A 可接在 10–J–Q–K 后，也可排在 2–3–4–5 前，不能跨接 K–A–2。

- **同花**要五张同花色。五张同花色中若有四张同点数、另一张不同，则优先按四条计分。

- **同花顺**同时满足连续点数与相同花色。10 到 A 的皇家同花顺共用同花顺的等级、次数和星球牌。
