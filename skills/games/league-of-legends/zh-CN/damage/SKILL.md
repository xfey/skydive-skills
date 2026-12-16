---
name: lol-damage
title: "伤害类型、双抗与穿透顺序"
description: "根据物理、魔法和真实伤害类型，判断目标实际生效的防御属性。"
app: league-of-legends
app_name: "League of Legends"
app_version: "Live"
category: games
lang: zh-CN
os: [macos, windows]
tags: ["团战结算","护甲","魔法抗性","穿甲","真实伤害"]
sources:
  - title: "Damage · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Damage"
  - title: "Armor penetration · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Armor_penetration"
  - title: "Magic penetration · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Magic_penetration"
---

# 伤害类型、双抗与穿透顺序

根据物理、魔法和真实伤害类型，判断目标实际生效的防御属性。

1. 按住 C 看自身属性，左键选中可见敌人查看双抗。伤害类型以技能说明为准，仅看加成属性无法确定。

2. 物理伤害受护甲影响，魔法伤害受魔法抗性影响。真实伤害无视双抗，普通全伤害护盾仍可吸收。

![物理伤害 · 护甲 → 护甲穿透 · 魔法伤害 · 魔抗 → 法术穿透 · 真实伤害 · 无视护甲和魔抗](./assets/damage.svg)

3. 有效抗性非负时，伤害乘以 100／（100＋有效抗性），再考虑其他修正。有效护甲 100 时，200 点物理伤害变为 100 点。

4. 抗性削减改变目标属性，其他队友也可受益。穿透仅影响拥有者计算伤害时忽略的抗性。先算削减，再算穿透。

5. 常规穿透先算百分比，再算固定值。穿甲提供固定护甲穿透。法术穿透也分百分比和固定值。
