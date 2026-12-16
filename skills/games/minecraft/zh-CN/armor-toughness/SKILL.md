---
name: minecraft-armor-toughness
title: "护甲值与盔甲韧性计算"
description: "读取护甲图标，计算单次受伤时的减伤比例。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["盔甲", "伤害", "生存", "盔甲韧性"]
sources:
  - title: "Minecraft Wiki · 盔甲"
    url: "https://zh.minecraft.wiki/w/%E7%9B%94%E7%94%B2"
  - title: "Minecraft Wiki · 伤害"
    url: "https://zh.minecraft.wiki/w/%E4%BC%A4%E5%AE%B3"
---

# 护甲值与盔甲韧性计算

按 `E`，悬停在已穿戴的盔甲上查看**护甲值**和**盔甲韧性**。分别累加四件装备的属性。

- 每个完整护甲图标表示 2 点护甲值，界面最多显示 20 点。韧性没有独立状态条。

- 针对 Java 版中可被盔甲减免的普通伤害，用 `A` 表示护甲值，`T` 表示韧性，`D` 表示初始伤害点数。

![护甲 20 · 韧性 0 · 输入 10 → 承受 4 · 护甲 20 · 韧性 8 · 输入 10 → 承受 3](./assets/armor-toughness.svg)

- 有效护甲值为 `min(20, max(A ÷ 5, A − D ÷ (2 + T ÷ 4)))`。每点有效护甲减免本次伤害的 4%。

- 护甲 20、韧性 8、初始伤害 10 时，有效护甲为 17.5。剩余 30% 即 3 点生命值，之后再计算其他减免。

- 摔落与溺水伤害绕过普通护甲。保护类魔咒和抗性提升另行计算。基岩版的盔甲减伤算法不同。
