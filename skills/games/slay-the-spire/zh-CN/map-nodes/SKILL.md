---
name: slay-the-spire-map-nodes
title: "地图图标、岔路与遭遇池"
description: "沿连线辨认房间，计算每幕剩余的简单普通战斗次数。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["地图", "精英", "首领", "幕"]
sources:
  - title: "Slay the Spire Wiki · Map locations"
    url: "https://slay-the-spire.fandom.com/wiki/Map_locations"
  - title: "Slay the Spire Wiki · Monsters"
    url: "https://slay-the-spire.fandom.com/wiki/Monsters"
  - title: "Slay the Spire Wiki · Elites"
    url: "https://slay-the-spire.fandom.com/wiki/Elites"
---

# 地图图标、岔路与遭遇池

按 `M` 或点右上角地图，从起点向上滚动到首领头像。悬停在图例条目上可突出同类节点。

- 离开房间后点下一排可达节点。沿虚线向上追踪，线在两排之间交叉时无法换路。羽翼之靴可有限次跨路线移动。

- 普通头像是普通战斗，带角头像是奖励遗物的精英，背后燃烧的精英额外强化并携带绿宝石钥匙。

![怪物 普通战斗 · 精英 遗物 · 火焰精英 绿钥匙 · 篝火 休息处 · 钱袋 商人 · 宝箱 宝藏 · 问号 未知 · 头像 首领](./assets/map-nodes.svg)

- 篝火提供一次休息处行动，钱袋是商人，宝箱是宝藏，**？**随机决定房间类型。比较路线汇合点和能绕开危险的分岔。

- 第一幕前**三**场普通战斗来自简单池，第二、三幕各有前**两**场。问号变成的普通怪物房也要计入。精英另用独立遭遇池。

- 前三幕末尾均有休息处和首领。前两幕击败首领后领取首领奖励，再进入下一幕。进阶 20 在第三幕增加第二名首领。
