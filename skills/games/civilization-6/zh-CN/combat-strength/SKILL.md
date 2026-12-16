---
name: civ6-combat-strength
title: "战斗预览与指数伤害"
description: "由有效战斗力估算伤害，核对地形、夹击与支援修正。"
app: civilization-6
app_name: "文明 VI"
app_version: "风云变幻"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["战斗力", "夹击", "支援", "伤害"]
sources:
  - title: "文明百科 · 单位战斗数据"
    url: "https://www.civilopedia.net/zh-CN/gathering-storm/concepts/combat_5/"
  - title: "文明百科 · 战斗加成"
    url: "https://www.civilopedia.net/zh-CN/gathering-storm/concepts/combat_7/"
---

# 战斗预览与指数伤害

选中单位，**悬停目标**。在战斗预览中读取双方修正后的战斗力、预计生命条和各项修正，再确认攻击。

- 普通命中时取 **Δ = 攻方战斗力 − 守方战斗力**。伤害约为 **30 × e^(0.04 × Δ)**，上下浮动约20%。按攻击类型选远程或近战数值。

- 领先10点时预期约45伤害。领先30点时约100，未计生命上限时约80至120，低值时满血目标仍可存活。

![战斗力差与预期伤害 · −10 → 20 · 0 → 30 · +10 → 45 · +20 → 67 · +30 → 100](./assets/combat-strength.svg)

- 普通近战反击将差值反过来计算。远程攻击通常不会立即受到反击。比较前先查受伤单位的战斗力减益。

- 守方可同时获得**丘陵+3**与**树林或雨林+3**，合计+6。跨河近战攻击通常−5。换一条边预览可查看变化。

- 完成**军事传统**后，近战目标旁每多一个合格友军，夹击+2。防守单位旁每个合格友军提供对近战的支援+2。分别围绕对应格计数。
