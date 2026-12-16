---
name: balatro-selection
title: "选牌、排序与拖动"
description: "调整一至五张牌的计分顺序，或用一次弃牌换掉多张牌。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["出牌", "弃牌", "点数", "花色"]
sources:
  - title: "Balatro Wiki · Controls"
    url: "https://balatrowiki.org/w/Controls"
  - title: "Balatro Wiki · Playing cards"
    url: "https://balatrowiki.org/w/Playing_cards"
---

# 选牌、排序与拖动

在下方手牌区左键点选 **1 至 5 张**扑克牌。选中的牌会抬起，再点一次放下，右键取消全部选牌。

- 手牌下方点**点数**，从 A 到 2 降序排列，相同点数相邻。点**花色**按 ♠、♥、♣、♦ 分组，组内点数降序。

- 按住牌面向左或向右拖过相邻牌，到目标位置松开。先自动排序，再手动微调。

![同一手牌 • 两种排序 · 点数 · 1 · 2 · 3 · 4 · 5 · ↓ · A♦ · K♥ · K♣ · 8♠ · 2♥ · 花色 · 1 · 2 · 3 · 4 · 5 · ↓ · 8♠ · K♥ · 2♥ · K♣ · A♦](./assets/selection.svg)

- 点**出牌**后，抬起的牌按画面从左到右结算。反向点击不会改变计分顺序，出牌前先看左侧牌型。

- 点**弃牌**只消耗一次弃牌机会，整批换掉且不计分，牌堆够时补牌。把杂牌随对子打出则消耗一次出牌。

- 设置中可互换出牌和弃牌按钮的位置，以文字为准。单独拖动上排小丑牌可改变效果顺序，已选手牌不变。
