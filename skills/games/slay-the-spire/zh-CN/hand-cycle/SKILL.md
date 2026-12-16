---
name: slay-the-spire-hand-cycle
title: "手牌上限与洗牌时机"
description: "判断下一次抽牌、手牌溢出和洗牌范围。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["手牌上限", "洗牌", "保留"]
sources:
  - title: "Slay the Spire Wiki · Draw Pile"
    url: "https://slay-the-spire.fandom.com/wiki/Draw_Pile"
  - title: "Slay the Spire Wiki · Discard Pile"
    url: "https://slay-the-spire.fandom.com/wiki/Discard_Pile"
  - title: "Slay the Spire Wiki · Retain"
    url: "https://slay-the-spire.fandom.com/wiki/Retain"
---

# 手牌上限与洗牌时机

查看手牌两侧的**抽牌堆**（`A`）与**弃牌堆**（`S`）数字。手牌、消耗堆和已生效的能力牌都不参与下一次常规洗牌。

- 抽完最后一张时抽牌堆暂时为空。再次需要抽牌时才将弃牌堆洗入。两堆都空则停止抽牌。

- 若余两张且手牌能放下五张，先抽两张，再洗牌，有足够牌时再抽三张。正在结算的抽牌牌通常赶不上这次洗牌。

![抽 5 张 牌堆余 2 · 先抽 2 张 牌堆已空 · 洗牌 仅洗弃牌堆 · 再抽 3 张 完成抽牌](./assets/hand-cycle.svg)

- 手牌**最多 10 张**。常规抽牌达到上限就停止，未抽到的牌留在抽牌堆。向满手牌中额外生成的牌通常会进入弃牌堆。

- 保留七张牌后只剩三个位置，下回合常规抽五张也只能抽三张。大量抽牌前可先打出或丢弃多余手牌。

- 搜索或查看抽牌堆的效果按牌面执行。预见只看到当前抽牌堆底，不会把弃牌堆洗回来。
