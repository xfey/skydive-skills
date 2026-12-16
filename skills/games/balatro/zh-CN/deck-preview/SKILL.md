---
name: balatro-deck-preview
title: "牌组预览与剩余抽牌"
description: "用点数、花色矩阵核对剩余牌与完整牌组，估算补牌命中率。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["牌组", "剩余牌", "点数", "花色"]
sources:
  - title: "Balatro Wiki · Playing cards"
    url: "https://balatrowiki.org/w/Playing_cards"
  - title: "Balatro Wiki · Hand size"
    url: "https://balatrowiki.org/w/Hand_size"
---

# 牌组预览与剩余抽牌

出牌时悬停**右下角牌堆**，下方数字为剩余可抽张数与牌组总张数。小型预览按花色和点数统计待抽牌。

- 沿花色行横看各点数列。同一格大于 1 可能来自复制牌。找同花就看一行合计，找相同点数就看一列合计。

- 点击牌堆展开。左侧显示牌组效果和统计，右侧可逐张查看，悬停辨认增强、版本和蜡封。

![剩余牌 • 红桃 K 只算一次 · 花色 · K · 其他点数 · 合计 · ♥ · 1 · 5 · 6 · ♠ ♣ ♦ · 2 · 12 · 14 · 合计 · 3 · 17 · 20 · 6 + 3 − 1 → 8 / 20 → 40%](./assets/deck-preview.svg)

- 回合中在展开界面顶部对照**剩余牌**与**完整牌组**。已在手中、本回合打出或弃掉的牌仍属完整牌组，通常本回合不会再抽到。

- 两类目标有重合时减去一次交集。剩余 6 张红桃和 3 张 K，包含一张红桃 K，则满足任一条件的牌共 8 张。

- 剩余 20 张里有 8 张目标牌，随机抽一张的命中率为 8/20。抽两张至少命中一次的概率为 1 − (12/20 × 11/19) ≈ 65%。
