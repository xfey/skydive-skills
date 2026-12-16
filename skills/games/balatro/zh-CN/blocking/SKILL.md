---
name: balatro-blocking
title: "持牌排除重复消耗牌"
description: "用持牌缩小随机牌池，在定向生成前腾出空间。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["重复牌", "马戏团长", "望远镜", "蓝色蜡封"]
sources:
  - title: "Balatro Wiki · Blocking"
    url: "https://balatrowiki.org/w/Blocking"
  - title: "Balatro Wiki · Showman"
    url: "https://balatrowiki.org/w/Showman"
---

# 持牌排除重复消耗牌

开包或重掷**之前**先看右上消耗牌区。持有的塔罗牌或星球牌通常不会在新生成的随机选项中重复出现。

- 想找土星，可留一张暂时不用的水星再开天体包。水星被排除，土星仍只是多个可能结果之一。

- 已持有的小丑牌以及当前商店、已开卡包中展示的牌也会排除一般重复项。因此上架的牌会影响下方卡包的随机选项。

![已持有水星 • 还能再出现吗 · 随机生成 → 无马戏团长 → 排除 · 随机生成 → 有马戏团长 → 可能出现 · 蓝色蜡封 → 对子获胜且有空位 → 水星](./assets/blocking.svg)

- 使用或卖出占位牌，它就能在后续随机生成中再次出现。已展示的牌不会改变。把目标牌一直留着也会挡住下一张随机同名牌。

- **马戏团长**允许重复出现小丑牌、塔罗牌、星球牌和幻灵牌。它生效时，留着不需要的牌就失去了筛选作用。

- 望远镜与蓝色蜡封定向生成特定星球牌，可绕过通常的重复限制。蓝色蜡封在回合结束时仍需要空位。
