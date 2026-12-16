---
name: balatro-secret-hands
title: "隐藏牌型与对应星球牌"
description: "凑出五张同点数或同花葫芦，让相应星球牌进入本局牌池。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["五条", "同花葫芦", "同花五条", "X行星"]
sources:
  - title: "Balatro Wiki · Poker hands"
    url: "https://balatrowiki.org/w/Poker_hands"
  - title: "Balatro Wiki · Planet cards"
    url: "https://balatrowiki.org/w/Planet_cards"
---

# 隐藏牌型与对应星球牌

打开**比赛信息 → 牌型**。每种隐藏牌型要在本局实际打出才会出现。仅选牌预览不会让对应星球牌进入商店和卡包。

- **五条**要五张同点数且不构成同花。1 级为 120 × 12，X行星每级加 35 筹码和 3 倍率。

- **同花葫芦**是三条加另一点数的对子，同时满足同花。初始 140 × 14，谷神星加 40 筹码和 4 倍率。

![五张牌 • 默认花色规则 · 9♣ · 9♠ · 9♥ · 9♦ · 9♣ · X行星 · 9♥ · 9♥ · 9♥ · 4♥ · 4♥ · 谷神星 · 9♥ · 9♥ · 9♥ · 9♥ · 9♥ · 阋神星](./assets/secret-hands.svg)

- **同花五条**同时满足五张同点数和同花。初始 160 × 16，阋神星加 50 筹码和 3 倍率。它优先于另两种隐藏牌型。

- 标准牌组每种点数只有四张。用死神把左牌变成右牌，或用神秘生物增加两张复制牌。转换花色也能凑同花葫芦。

- 四指可把同花条件降至四张，五张牌的点数仍须满足三带二或五张相同的要求。
