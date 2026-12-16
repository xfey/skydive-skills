---
name: balatro-joker-sacrifice
title: "灵质、生命十字章与妖法的代价"
description: "缩小随机小丑牌目标范围，计算手牌上限损失与永恒牌的保留规则。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["灵质", "生命十字章", "妖法", "永恒"]
sources:
  - title: "Balatro Wiki · Ectoplasm"
    url: "https://balatrowiki.org/w/Ectoplasm"
  - title: "Balatro Wiki · Ankh"
    url: "https://balatrowiki.org/w/Ankh"
  - title: "Balatro Wiki · Hex"
    url: "https://balatrowiki.org/w/Hex"
  - title: "Balatro Wiki · Spectral cards"
    url: "https://balatrowiki.org/w/Spectral_cards"
---

# 灵质、生命十字章与妖法的代价

点**使用**前悬停检查顶排各小丑牌的版本和永恒贴纸。拖动只改变顺序。若要锁定随机目标，可在允许时卖掉其他候选，只留一个符合条件的目标。

- **灵质**随机将一张基础版本小丑牌变为负片（小丑牌槽位 +1）。本局第一次用手牌上限减 1，第二次再减 2，第三次再减 3。

- 手牌上限从八张开始，用两次剩五张，三次剩两张。低于五张后，没有其他效果就无法打出常规五张牌型或满足灵媒的要求。

![灵质 • 累计手牌上限 · 初始 8 → 第一次 −1 7 → 第二次 −2 5 → 第三次 −3 2 · 生命十字章 复制 1 张 · 妖法 多彩 1 张 · 永恒 两种情况下都保留](./assets/joker-sacrifice.svg)

- **生命十字章**复制随机一张已持有的小丑牌，摧毁其余牌。为复制品预留一个小丑牌槽位。复制品继承累计加成和贴纸，但会移除负片版本。

- **妖法**给随机一张基础版本小丑牌添加 ×1.5 的多彩版本，摧毁其余牌。已有特殊版本的牌不能被选为目标，但也不会因此免于摧毁。

- **永恒**牌不能出售或摧毁。若符合其他条件，仍可能成为目标。有空位时，幽灵可生成稀有小丑牌，资金变为 $0，负债也会清除。灵魂则生成传说小丑牌。
