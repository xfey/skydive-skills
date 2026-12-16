---
name: slay-the-spire-unknown-rooms
title: "未知房间概率与事件代价"
description: "估算问号房概率变化，分辨事件选项的永久代价。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["事件", "未知房间", "佛珠手链"]
sources:
  - title: "Slay the Spire Wiki · Unknown Location"
    url: "https://slay-the-spire.fandom.com/wiki/Unknown_Location"
  - title: "Slay the Spire Wiki · Events"
    url: "https://slay-the-spire.fandom.com/wiki/Events"
  - title: "Slay the Spire Wiki · Golden Idol"
    url: "https://slay-the-spire.fandom.com/wiki/Golden_Idol"
---

# 未知房间概率与事件代价

地图上的**？**要进入后才揭晓结果。标准模式每幕初始普通战斗 10%、商店 3%、宝藏 2%，其余 85% 为事件。

- 每次未出现的类型，下一个问号房的概率增加其初始百分点。出现的类型自身重置为基础值，事件占剩余部分。

- 连续两个纯事件后，下个问号房的基准概率为战斗 30%、商店 9%、宝藏 6%。地图明示的商店不属于这串问号抽取。

![每幕开始 初始概率 · 未出现时增加 · 普通战斗 10% · 加 10 个百分点 · 商店 3% · 加 3 个百分点 · 宝藏 2% · 加 2 个百分点 · 事件 剩余概率，初始为 85%](./assets/unknown-rooms.svg)

- 佛珠手链阻止问号直接变成普通战斗，事件本身仍可引发战斗。小宝箱使每第四个问号变为宝藏，选路前可读遗物计数。

- 读方括号中的行动和旁边的代价。当前生命可回复，最大生命影响上限，诅咒会占用以后的抽牌位。灰色选项表示条件不足。

- 拿取金神像后还会出现代价选择。继续前读清后续文字。进阶 15 会恶化多种事件条件，应按当前显示值计算。
