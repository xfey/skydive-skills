---
name: slay-the-spire-defect-focus
title: "故障机器人的被动数值、集中与激发收益"
description: "计算闪电、冰霜、黑暗和等离子在各触发时点的收益。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["故障机器人", "集中", "闪电", "冰霜", "黑暗", "等离子"]
sources:
  - title: "Slay the Spire Wiki · Orbs"
    url: "https://slay-the-spire.fandom.com/wiki/Orbs"
  - title: "Slay the Spire Wiki · Focus"
    url: "https://slay-the-spire.fandom.com/wiki/Focus"
  - title: "Slay the Spire Wiki · Loop"
    url: "https://slay-the-spire.fandom.com/wiki/Loop"
---

# 故障机器人的被动数值、集中与激发收益

悬停在故障机器人头顶球位比较被动与激发值。血条下读取**集中**。负集中可将常规收益降至零。

- **闪电**在回合末对随机敌人造成 3 点伤害，激发时为 8，两者均加一次集中。电动力学使闪电命中全体。

- **冰霜**在回合末提供 2 格挡，激发时为 5，均加集中。2 集中下两个冰霜球被动共给 8 格挡，不受敏捷和脆弱影响。

![充能球 · F 为集中 被动 → 激发 · 闪电 3 + F → 8 + F · 冰霜 2 + F → 5 + F · 黑暗 增长 6 + F → 累计值 · 等离子 1 能量 → 2 能量](./assets/defect-focus.svg)

- **黑暗**初始储存 6 点伤害，每次被动增加 6 加集中的数值。激发时按累计值攻击当前生命最低的敌人，集中影响后续增长。

- **等离子**在回合开始提供 1 能量，激发时给 2，不受集中影响。现在激发可将后续供能换成立即可用的能量。

- 2 集中时对最右冰霜球用双重释放获得 14 格挡，该球随后离场。预测回合末防御时要扣掉它原本会给的 4 格挡。
