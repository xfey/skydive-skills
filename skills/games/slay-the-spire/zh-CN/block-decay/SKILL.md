---
name: slay-the-spire-block-decay
title: "格挡获取、保留与衰减"
description: "计算脆弱下的卡牌格挡，比较三种跨回合保留方式。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["格挡", "敏捷", "脆弱", "壁垒"]
sources:
  - title: "Slay the Spire Wiki · Block"
    url: "https://slay-the-spire.fandom.com/wiki/Block"
  - title: "Slay the Spire Wiki · Frail"
    url: "https://slay-the-spire.fandom.com/wiki/Frail"
  - title: "Slay the Spire Wiki · Calipers"
    url: "https://slay-the-spire.fandom.com/wiki/Calipers"
---

# 格挡获取、保留与衰减

血条旁蓝盾显示格挡，逐点抵消伤害，最多 **999 点**。祭品等明确写着失去生命的效果会绕过格挡。

- 普通卡牌格挡先加敏捷，若脆弱再乘 0.75，向下取整且最低为零。基础格挡 5 的防御在 2 敏捷和脆弱下获得 5 点格挡。

- 冰霜球、金属化和遗物提供的格挡不受这两项影响。比较格挡与敌方意图时计入回合结束才获得的部分。

![回合开始前 28 格挡 · 默认 0 · 外卡钳 28 − 15 = 13 · 残影 这次保留 28 · 壁垒 每次保留剩余值](./assets/block-decay.svg)

- 下回合开始时通常清空剩余格挡。**外卡钳**改为失去 15 点，受击后余下 28 点时可留下 13 点。

- **残影**每层可保留一次剩余格挡，**壁垒**在本场战斗每回合都保留。生效时两者都能免去外卡钳的扣减。

- 闪躲翻滚在下回合新增格挡，原有格挡仍按常规规则衰减。
