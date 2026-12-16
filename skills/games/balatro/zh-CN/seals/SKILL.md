---
name: balatro-seals
title: "蜡封颜色与消耗牌空位"
description: "按蜡封颜色决定打出、保留或弃掉，并为生成的牌预留位置。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["红色蜡封", "蓝色蜡封", "金色蜡封", "紫色蜡封"]
sources:
  - title: "Balatro Wiki · Card modifiers"
    url: "https://balatrowiki.org/w/Card_modifiers"
  - title: "Balatro Wiki · Red Seal"
    url: "https://balatrowiki.org/w/Red_Seal"
---

# 蜡封颜色与消耗牌空位

悬停查看扑克牌上的彩色蜡封。新蜡封覆盖原蜡封，增强和版本保留。

- **红色蜡封**让该牌计分或留手效果多触发一次。红色蜡封钢铁牌留手连乘两次 1.5，红色蜡封黄金牌留到回合末给 $6。

- **金色蜡封**每次打出并计分给 $3。未计分的杂牌没有收益。黄金牌增强则要留到回合末才给钱。

![蜡封 • 操作 • 结果 · 红色蜡封 → 计分或留手 → 额外触发 1 次 · 金色蜡封 → 打出并计分 → $3 · 蓝色蜡封 → 留手至获胜 → 星球牌 · 紫色蜡封 → 弃掉 → 塔罗牌](./assets/seals.svg)

- **蓝色蜡封**需要在击败盲注时仍留在手中。它生成最后打出的牌型对应的星球牌，与蜡封牌本身点数无关。

- **紫色蜡封**被弃掉时生成塔罗牌。选中后点弃牌。作为杂牌随手打出不会触发蜡封。

- 蓝、紫色蜡封都需要右上消耗牌区有空位。可先使用或卖掉存牌。两个蓝色蜡封遇到一个空位，只能存入一张星球牌。
