---
name: balatro-hud
title: "盲注目标与回合分数"
description: "在左栏区分牌型预览与回合累计分数，算出还差多少分过关。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["界面", "回合分数", "筹码", "倍率"]
sources:
  - title: "Balatro Wiki · Gameplay loop"
    url: "https://balatrowiki.org/w/Run_Info"
  - title: "Balatro Wiki · Hands"
    url: "https://balatrowiki.org/w/Hands"
---

# 盲注目标与回合分数

左上盲注面板写着**至少得分**。用目标减去下方的**回合分数**，就是本盲注还差的分数。

- 点击扑克牌使其抬起。左栏中段显示牌型与等级，下方预览蓝色筹码与红色倍率的乘式。出牌后才会结算单牌和小丑牌加成。

- 每次出牌结算后，最终乘积累加到回合分数。达到目标就立即结束本回合，即使还有出牌次数。

![左栏 • 距离目标 · 目标 800 → 回合分数 530 → 还差 270 · 对子 • 等级 1 · 10 筹码 · × 2 倍率 · 出牌 2 · 弃牌 1 · $17 · 底注 2/8 · 回合 4 · 剩余每手平均需 135 分](./assets/hud.svg)

- **出牌次数**和**弃牌次数**分别表示还能出几手、换几批牌。通常开局为 4 次和 3 次。牌下方的数字表示手牌数量。

- 黄色金额是可用资金。下方**底注**显示通往第 8 底注的进度。进入盲注时**回合**数增加，跳过则不增加。

- 出牌用尽或无牌可出时仍未达标就会输掉本局。进入新盲注后，回合分数清零，出牌与弃牌次数刷新。
