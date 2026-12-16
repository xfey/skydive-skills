---
name: slay-the-spire-attack-math
title: "攻击倍率与取整"
description: "从基础伤害、力量、攻击方减益和目标状态推算每段伤害。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["力量", "虚弱", "易伤", "愤怒"]
sources:
  - title: "Slay the Spire Wiki · Strength"
    url: "https://slay-the-spire.fandom.com/wiki/Strength"
  - title: "Slay the Spire Wiki · Weak"
    url: "https://slay-the-spire.fandom.com/wiki/Weak"
  - title: "Slay the Spire Wiki · Vulnerable"
    url: "https://slay-the-spire.fandom.com/wiki/Vulnerable"
  - title: "Slay the Spire Wiki · Wrath"
    url: "https://slay-the-spire.fandom.com/wiki/Wrath"
---

# 攻击倍率与取整

瞄准敌人可读到修正后的攻击值。手算从牌组中的原始牌面开始，若把瞄准后的数值当基础值就会重复计算。

- 普通单段伤害为**最大值（0，向下取整（（基础伤害＋力量）× 虚弱 × 易伤 × 姿态））**。无对应状态时倍率为 1，特殊卡牌会改变力量系数。

- 攻击方虚弱乘 0.75，防守方易伤乘 1.5。层数通常延长持续时间，同一状态的倍率不会逐层相乘。

![基础值加力量 5 + 2 · 虚弱 ×0.75 5.25 · 易伤 ×1.5 7.875 · 愤怒 ×2 15.75 · 取整后打三次 15 × 3 = 45](./assets/attack-math.svg)

- 愤怒使造成和受到的攻击伤害翻倍，神格使造成的攻击伤害变为三倍。每段最后才舍去小数。图中基础 5、力量 2，经三项倍率修正后每段为 15。

- 每段取整后依次扣除剩余格挡。若无其他触发，三段 15 打在 17 格挡上共损失 28 点生命。

- 纸蛙使敌人的易伤倍率变为 1.75，纸鹤使敌人的虚弱倍率变为 0.60。中毒、闪电和荆棘另行计算。
