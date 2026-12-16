---
name: lol-recipe
title: "合成路线与剩余购买价格"
description: "沿合成树核对已购组件，计算合成大件还需支付的金币。"
app: league-of-legends
app_name: "League of Legends"
app_version: "Live"
category: games
lang: zh-CN
os: [macos, windows]
tags: ["商店经济","合成路线","可合成","组件","合成费"]
sources:
  - title: "Shop · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Shop"
  - title: "Item · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Item"
---

# 合成路线与剩余购买价格

沿合成树核对已购组件，计算合成大件还需支付的金币。

1. 按 P，在列表单击成装。右侧合成树顶部为成品，向下沿分支查看价格较低的散件。

2. 点击组件查看详情。合成树上方的“可合成”列出后续装备，点目标大件返回对应路线。

![成装 · 已拥有 ✓ · 未购买 · 合成费 · 应付＝缺少的组件＋合成费](./assets/recipe.svg)

3. 背包里已有的组件自动抵扣剩余价格。每件只抵一个匹配节点，已合成的中件包含下级散件价值。

4. 应付金币＝总价减去本次消耗的组件价值。组件齐全时只付合成费，缺件也可在购买成装时一次补齐。

5. 在商店范围内右键目标节点，或选中后点“购买”。匹配组件自动合并为成品，单独购买新散件则需要空格。
