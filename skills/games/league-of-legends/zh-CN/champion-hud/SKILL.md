---
name: lol-champion-hud
title: "生命值、资源条、经验环与技能状态"
description: "从底部英雄头像读到技能栏，判断升级进度和可施放状态。"
app: league-of-legends
app_name: "League of Legends"
app_version: "Live"
category: games
lang: zh-CN
os: [macos, windows]
tags: ["界面信号","经验环","资源条","技能冷却","增益与减益"]
sources:
  - title: "Experience (champion) · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Experience_(champion)"
  - title: "Settings · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Settings"
---

# 生命值、资源条、经验环与技能状态

从底部英雄头像读到技能栏，判断升级进度和可施放状态。

1. 底部头像旁的数字是当前等级，周围的经验环表示下一级进度。悬停可读具体经验值。

2. 通常累计 280 经验升 2 级，累计 660 升 3 级。经验环满后获得技能点，Q、W、E、R 上方亮起的加号表示可升级。

![经验 · 被动 · 技能 · 召唤师技能 · 生命 · 资源 · 状态](./assets/champion-hud.svg)

3. 长条上方显示当前与最大生命值，下方可能是法力、能量或英雄专属资源。部分英雄没有消耗型资源。

4. 悬停查看被动和技能。扇形遮罩加数字表示冷却，小数字可能为充能层数。单纯变暗也可能是资源不足或受到控制。

5. 查看技能栏周围的增益、减益图标及层数，外圈变化表示剩余时间。悬停查看来源与效果。
