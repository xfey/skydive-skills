---
name: balatro-held-effects
title: "留手的 Q、K 与钢铁牌"
description: "排列未打出的手牌，让射月、男爵、哑剧演员与回合末收益配合。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["钢铁牌", "男爵", "哑剧演员", "射月"]
sources:
  - title: "Balatro Wiki · Activation sequence"
    url: "https://balatrowiki.org/w/Scoring"
  - title: "Balatro Wiki · Mime"
    url: "https://balatrowiki.org/w/Mime"
---

# 留手的 Q、K 与钢铁牌

想留手的牌不要选中。打出的牌计分后、补牌前，游戏会**从左到右**检查仍在手中的牌。

- **射月**让每张留手 Q 加 13 倍率，**男爵**让每张留手 K 乘 1.5 倍率。把 Q 拖到 K 左边，让加成参与连乘。

- 钢铁牌先乘 1.5，再结算该牌的留手小丑牌效果。钢铁 K 配男爵为 ×2.25。打出这张 K 会失去本手的两项留手收益。

![留手顺序 • 初始倍率 3 · Q♥ +13 → 钢铁 K♣ ×1.5 → 男爵 ×1.5 → 倍率 36 · 钢铁 K♣ ×1.5 → 男爵 ×1.5 → Q♥ +13 → 倍率 19.75](./assets/held-effects.svg)

- **哑剧演员**让每项留手能力多触发一次，红色蜡封再多一次。两者齐备时，上述钢铁 K 可提供 (1.5 × 1.5)³ ≈ ×11.39。

- 仅留在手中不会结算扑克牌的闪箔、镭射或多彩版本。被削弱的牌也会失去留手能力。

- 回合结束时，黄金牌给 $3，蓝色蜡封在有空位时生成制胜牌型的星球牌。哑剧演员会额外触发一次这些回合末效果。
