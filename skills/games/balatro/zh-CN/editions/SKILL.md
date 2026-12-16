---
name: balatro-editions
title: "版本与负片槽位"
description: "读懂版本提示，区分加成阶段并计算移除负片后的容量。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["闪箔", "镭射", "多彩", "负片"]
sources:
  - title: "Balatro Wiki · Card modifiers"
    url: "https://balatrowiki.org/w/Card_modifiers"
  - title: "Balatro Wiki · Activation sequence"
    url: "https://balatrowiki.org/w/Scoring"
---

# 版本与负片槽位

悬停上方小丑牌或下方扑克牌看版本。一张牌至多有一种版本。已有增强和蜡封的扑克牌也能带版本。

- **闪箔**加 50 筹码，**镭射**加 10 倍率，**多彩**乘 1.5 倍率。同一阶段内尽量让加法先于乘法。

- 扑克牌需参与计分。版本在增强和金色蜡封之后、单牌计分小丑牌之前触发。重复触发也会重算版本。

![版本效果 • 槽位变化 · 闪箔 +50 筹码 · 镭射 +10 倍率 · 多彩 ×1.5 倍率 · 已满 5 / 5 → 买入负片 6 / 6 → 卖出负片 5 / 5](./assets/editions.svg)

- 小丑牌的闪箔、镭射先于独立能力，多彩在其后。复制能力不会复制来源牌的版本。

- **负片**令所属区域增加一个槽位。已有 5/5 张小丑牌时买入负片变 6/6，卖掉这张负片又回到 5/5，不会空出位置。

- 帕奇欧在离开商店时可生成负片消耗牌。额外位置只属于消耗牌区。负片本身没有直接分数加成。
