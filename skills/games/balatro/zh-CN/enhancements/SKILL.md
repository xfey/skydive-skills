---
name: balatro-enhancements
title: "八种增强与触发条件"
description: "替换增强前，对照计分、留手与回合结束时的收益。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["增强", "玻璃牌", "钢铁牌", "幸运牌"]
sources:
  - title: "Balatro Wiki · Card modifiers"
    url: "https://balatrowiki.org/w/Card_modifiers"
  - title: "Balatro Wiki · Glass Card"
    url: "https://balatrowiki.org/w/Glass_Card"
---

# 八种增强与触发条件

悬停手牌或牌组中的扑克牌。每张可同时有**一种增强**、一种版本和一种蜡封。新增强会覆盖旧增强，保留另两层。

- **奖励牌**计分时加 30 筹码，**倍率牌**加 4 倍率。**万能牌**能以任意花色凑同花和触发效果，也会被任意花色削弱类 Boss 克制。

- **玻璃牌**每次计分乘 2 倍率，计分完后做一次 1/4 概率的碎裂判定。重复触发能反复翻倍，不增加判定次数。

![何时应该留牌 · 打出 玻璃牌 → 计分两次 ×2 ×2 → 碎裂判定 1/4 · 留手 • 钢铁牌 每手 ×1.5 · 留手 • 黄金牌 回合末 $3](./assets/enhancements.svg)

- **幸运牌**每次计分分别判定 +20 倍率（1/5）和 $20（1/15）。两项可能同时成功。

- **石头牌**失去点数与花色。只要打出就参与计分，即使随对子打出也一样。未被削弱时给 50 筹码，替代点数筹码。

- **钢铁牌**留手时每次出牌乘 1.5 倍率。**黄金牌**留到获胜回合结束给 $3。打出去就失去相应留手收益。
