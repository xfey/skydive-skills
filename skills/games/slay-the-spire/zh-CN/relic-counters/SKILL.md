---
name: slay-the-spire-relic-counters
title: "跨战斗计数与触发阈值"
description: "在战斗结束前安排攻击、出牌、回合和洗牌计数。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["钢笔尖", "墨水瓶", "双节棍", "开心小花", "日晷"]
sources:
  - {title: "Slay the Spire Wiki · Pen Nib", url: "https://slay-the-spire.fandom.com/wiki/Pen_Nib"}
  - {title: "Slay the Spire Wiki · Ink Bottle", url: "https://slay-the-spire.fandom.com/wiki/Ink_Bottle"}
  - {title: "Slay the Spire Wiki · Happy Flower", url: "https://slay-the-spire.fandom.com/wiki/Happy_Flower"}
  - {title: "Slay the Spire Wiki · Sundial", url: "https://slay-the-spire.fandom.com/wiki/Sundial"}
  - {title: "Slay the Spire Wiki · Nunchaku", url: "https://slay-the-spire.fandom.com/wiki/Nunchaku"}
---

# 跨战斗计数与触发阈值

出最后一张牌前查看遗物下的数字。这五种计数能跨战斗保留，收尾牌本身和它额外打出的牌也要计入。

- **钢笔尖**让每第十张攻击牌伤害翻倍。显示 9 时下一张攻击牌就会用掉，即使只是低伤铺垫。多段攻击计一次，所有段均翻倍。

- **双节棍**在每第十张攻击牌时获得 1 能量。**墨水瓶**每打十张任意牌抽一张，需留出手牌位置。

![钢笔尖 · 9 下张攻击伤害翻倍 · 墨水瓶 · 9 下张牌抽 1 张 · 双节棍 · 9 下张攻击获得 1 能量 · 开心小花 · 2 下回合获得 1 能量 · 日晷 · 2 下次洗牌获得 2 能量](./assets/relic-counters.svg)

- **开心小花**每三回合提供 1 能量，战斗结束时为 2 则下场首回合多 1 能量。**日晷**每洗牌三次获得 2 能量。

- 钢笔尖在 8 时用攻击牌击杀可停在 9。已到 9 时可用药水收尾保留翻倍，但要权衡药水价值。

- 写明**在同一回合内**的手里剑、开信刀等每回合重计，无法把未完成的次数带进下一场。
