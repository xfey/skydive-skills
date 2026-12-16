---
name: slay-the-spire-defect-queue
title: "故障机器人的球位与最右侧激发"
description: "预测满栏时移出的球，区分循环、双重释放与递归。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["故障机器人", "生成", "激发", "循环", "递归"]
sources:
  - {title: "Slay the Spire Wiki · Orbs", url: "https://slay-the-spire.fandom.com/wiki/Orbs"}
  - {title: "Slay the Spire Wiki · Orb Slots", url: "https://slay-the-spire.fandom.com/wiki/Orb_Slots"}
  - {title: "Slay the Spire Wiki · Dualcast", url: "https://slay-the-spire.fandom.com/wiki/Dualcast"}
  - {title: "Slay the Spire Wiki · Recursion", url: "https://slay-the-spire.fandom.com/wiki/Recursion"}
  - {title: "Slay the Spire Wiki · Loop", url: "https://slay-the-spire.fandom.com/wiki/Loop"}
---

# 故障机器人的球位与最右侧激发

从故障机器人头顶弧线上**最右侧已占用的球位**开始读。该球最先激发。默认三个栏位，破损核心在战斗开始生成一个闪电球。

- 生成时填入最靠右的空位。满栏时最右球先激发，其余向右移，新球进入最左侧。

- 从左到右为黑暗、冰霜、闪电时，生成等离子会立即激发闪电。下一个变成冰霜，无需额外操作。

![之前 已满 · 黑暗 最新 · 冰霜 中间 · 闪电 最先激发 · 之后 生成等离子 · 等离子 最新 · 黑暗 中间 · 冰霜 最先激发](./assets/defect-queue.svg)

- **双重释放**连续激发最右球两次，只移走该球。**递归**激发一次再生成同样的球，保留黑暗球积累的伤害。

- **循环**在回合开始触发最右球的被动且不移除。回合末被动从右向左结算，最后一次出牌后要确认首球。

- 增加栏位会推迟满栏激发。失去已占用的栏位时，球直接消失且不激发。零栏位无法生成，栏位上限为十。
