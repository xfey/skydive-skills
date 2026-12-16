---
name: balatro-hidden-cards
title: "用排序推断背面朝上的牌"
description: "借相邻明牌与补牌时机缩小暗牌的点数和花色范围。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["鱼", "房屋", "标记", "车轮"]
sources:
  - title: "Balatro Wiki · The Fish"
    url: "https://balatrowiki.org/w/The_Fish"
  - title: "Balatro Wiki · The House"
    url: "https://balatrowiki.org/w/The_House"
  - title: "Balatro Wiki · The Mark"
    url: "https://balatrowiki.org/w/The_Mark"
---

# 用排序推断背面朝上的牌

点手牌下方**点数**。即使背面朝上也按 A 到 2 降序排列。常规排序中，两张 9 之间的暗牌也必定是 9。

- 点**花色**按 ♠ → ♥ → ♣ → ♦ 分组。常规排序下，两张正面朝上的红桃之间的暗牌也是红桃。处在分组边界时需保留多种可能。

- 选中一张暗牌，切换排序时追踪它。选牌中有暗牌时左栏可能显示 **???**。排序只能缩小范围，无法保证看穿每张牌。

![同一张选中的暗牌 • 两个约束 · 9♠ · ? 点数 9 · 9♣ · J♥ · ? 红桃 · 6♥ · 点数 9 → 花色 ♥ → 9♥](./assets/hidden-cards.svg)

- **房屋**让起手全部背面朝上。先弃一批补入明牌作参照。**鱼**让出牌后补的牌背面朝上，弃牌后补的牌则正面朝上。

- **标记**隐藏人物牌，通常是 J/Q/K。按点数看 A 与 10 之间的暗牌区。**车轮**每抽一张有 1/7 概率背面朝上，牌背本身不透露点数。

- 符合条件的暗牌仍正常计分。推断完后，出牌前恢复玻璃牌或首张计分人物牌所需的手动顺序。
