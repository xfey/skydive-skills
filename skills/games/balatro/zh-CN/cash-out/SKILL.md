---
name: balatro-cash-out
title: "回合结算与利息档位"
description: "在奖励入账前计算利息，估算余额跌破 5 的倍数时损失的收益。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["利息", "结算", "种子基金", "摇钱树"]
sources:
  - title: "Balatro Wiki · Interest"
    url: "https://balatrowiki.org/w/Interest"
  - title: "Balatro Wiki · Money"
    url: "https://balatrowiki.org/w/Economy"
---

# 回合结算与利息档位

在奖励入账前看左侧黄色**金额**。通常**每满 $5 得 $1 利息**，存到 $25 即达 $5 上限。负余额没有利息。

- $24 只能拿 $4 利息。留手黄金牌先给 $3，使余额升到 $27，能拿 $5 利息。盲注奖励和剩余出牌补贴不会计入本次本金。

- **种子基金**把上限提高到 $10，存 $50 拿满。**摇钱树**提高到 $20，存 $100 拿满。每档仍需 $5。

![利息 • 拿满所需余额 · 上限来源 · 存款 · 利息 · 基础 · $25 · $5 · 种子基金 · $50 · $10 · 摇钱树 · $100 · $20](./assets/cash-out.svg)

- 白注下小盲注、大盲注、普通 Boss 和终局 Boss 通常分别奖励 $3、$4、$5、$8。从红注起小盲注本身奖励为 $0。

- 通常每剩一次出牌得 $1，剩余弃牌不给钱。绿色牌组改为每剩一次出牌得 $2、一次弃牌得 $1，且无利息。

- 看完明细点**结算**。从 $30 花掉 $6 只剩 $24，若下次结算前没有其他收入，就会少拿 $1 利息。
