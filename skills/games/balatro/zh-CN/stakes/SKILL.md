---
name: balatro-stakes
title: "赌注叠加与小丑牌贴纸"
description: "识别八档难度，评估永恒锁位、易腐倒计时与租用开支。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["赌注", "永恒", "易腐", "租用"]
sources:
  - title: "Balatro Wiki · Stakes"
    url: "https://balatrowiki.org/w/Stakes"
  - title: "Balatro Wiki · Rental"
    url: "https://balatrowiki.org/w/Rental"
  - title: "Balatro Wiki · Perishable"
    url: "https://balatrowiki.org/w/Perishable"
---

# 赌注叠加与小丑牌贴纸

进入**开始游戏 → 新游戏**，选牌组并切换赌注。用该牌组在已解锁的最高赌注获胜，可解锁下一档。白注以上可在**比赛信息 → 赌注**看叠加规则。

- **白注**是基准。**红注**取消小盲注奖励。**绿注**加快目标增长，之后的**紫注**再次加快。底注 8 基础值依次从 50,000 升至 100,000 和 200,000。

- 从**黑注**起悬停查看商店与包内小丑牌的**永恒**贴纸。永恒牌不能卖也不能摧毁。**蓝注**每回合少一次弃牌，通常从三次降为两次。

![每档赌注保留此前规则 · 白注 基础 → 红注 小盲注 $0 → 绿注 增长加快 → 黑注 永恒 · 蓝注 弃牌 −1 → 紫注 再次加快 → 橙注 5 回合 → 金注 每回合 −$3](./assets/stakes.svg)

- **橙注**加入**易腐**。实际打完五回合后牌被削弱，仍占位置。悬停看剩余回合，跳过不扣次数。永恒与易腐互斥。

- **金注**加入**租用**。通常买入只需 $1，每回合奖励前扣 $3，可导致负债。租用能与另两种贴纸之一共存，易腐到期后仍收费。

- 彩色通关贴纸记录带着该小丑牌获胜的最高赌注。在设置里隐藏这些徽记不会取消局内贴纸的惩罚。
