---
name: slay-the-spire-intent-icons
title: "意图图标与来袭伤害"
description: "辨认复合意图，在使用格挡牌前算清攻击总量。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["意图", "多段攻击", "符文圆顶"]
sources:
  - title: "Slay the Spire Wiki · Intent"
    url: "https://slay-the-spire.fandom.com/wiki/Intent"
  - title: "Slay the Spire Wiki · Weak"
    url: "https://slay-the-spire.fandom.com/wiki/Weak"
---

# 意图图标与来袭伤害

悬停在敌人头顶的意图图标上。武器旁的 **12** 是单次伤害，**5 × 3** 是每次 5 点、共三次。武器外形随伤害变化。

- 盾牌表示格挡，上箭头表示强化，紫色图案代表施加负面效果，加强版图案表示强力削弱。复合图标中的两种行动都会发生。

- 睡眠或眩晕通常会让敌人跳过行动。逃跑的敌人若存活会离场。**？**可能是分裂、召唤、变身、复活或爆炸，需结合状态计数判断。

![攻击 12 · 多段 5 × 3 · 防御 格挡 · 强化 增益 · 削弱 负面效果 · 强力削弱 强力负面效果 · 睡眠 暂不行动 · 眩晕 跳过行动 · 逃跑 离场 · 未知 特殊行动](./assets/intent-icons.svg)

- 若意图保持 12 和 5 × 3，总伤害为 27。已有 18 点格挡时预计损失 9 点生命。有缓冲、荆棘或无实体时改为逐段结算。

- 显示值已包含当前力量、虚弱、易伤和愤怒姿态的影响。状态变化后重新查看，先行动的敌人可能改变后续伤害。

- 符文圆顶会隐藏意图。瞄准时，眼部攻击等有攻击意图条件的牌仍可通过发光提示目标要攻击，但无法得知伤害。
