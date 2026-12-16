---
name: balatro-spectral-cards
title: "幻灵牌改造与随机损失"
description: "对照精确复制、蜡封、整手转换与火祭的五张牌代价。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["火祭", "神秘生物", "既视感", "入迷"]
sources:
  - title: "Balatro Wiki · Spectral cards"
    url: "https://balatrowiki.org/w/Spectral_cards"
  - title: "Balatro Wiki · Card modifiers"
    url: "https://balatrowiki.org/w/Card_modifiers"
---

# 幻灵牌改造与随机损失

打开**幻灵包**看临时手牌。指定目标的效果才需要选牌。随机摧毁会从整手牌里抽取，贵重牌也可能被选中。

- **神秘生物**为一张选中牌增加两张完整复制品，保留原牌及其修饰效果。**火祭**随机摧毁五张手牌，获得 $20。

- 每次给一张选中牌加一种蜡封。**既视感**加红色以重复触发，**入迷**加蓝色以留手生成制胜牌型的星球牌，**护身符**加金色计分得 $3，**灵媒**加紫色弃掉生成塔罗牌。

![牌组张数 • 永久变化 · 神秘生物 → 保留 1 → 增加 2 → 净增 2 · 火祭 → 随机摧毁 5 → 获得 $20 → 净减 5 · 严峻 → 移除 1 → 增加 2 张 A → 净增 1](./assets/spectral-cards.svg)

- **光环**为一张选中的基础版本扑克牌加闪箔、镭射或多彩。更换蜡封会覆盖旧蜡封，光环使用独立的版本位置。

- **符印**把整手变为同一随机花色。**占卜**把整手变为同一随机点数，并永久减少一张手牌上限。两者都不能指定结果。

- 使魔、严峻、咒语均随机摧毁一张手牌，再加入增强牌。依次为三张人物牌、两张 A 或四张数字牌。
