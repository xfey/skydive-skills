---
name: slay-the-spire-hud
title: "顶栏与战斗界面"
description: "区分本局资源和战斗数值，在地图上确认首领。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["界面", "生命", "金币", "层数"]
sources:
  - title: "Slay the Spire Wiki · Map locations"
    url: "https://slay-the-spire.fandom.com/wiki/Map_locations"
  - title: "Slay the Spire Wiki · Relics"
    url: "https://slay-the-spire.fandom.com/wiki/Relics"
  - title: "Slay the Spire Wiki · Potions"
    url: "https://slay-the-spire.fandom.com/wiki/Potions"
---

# 顶栏与战斗界面

左上角红心旁显示**当前生命值 / 最大生命值**。金币图标旁是可用余额，每瓶药水占一个栏位。

- 悬停在层数图标上查看位置。开启进阶时，火焰旁的数字表示难度。角色名附近的三色钥匙图案记录本局收集进度。

- 右上角按地图按钮或 `M`，向上滚动到顶端查看首领头像。牌组按钮（`D`）显示永久卡牌，齿轮（`Esc`）打开设置。

![顶栏 生命 · 金币 · 药水 · 本局 层数 · 进阶 · 查看 M · D · Esc · 遗物 计数 · 角色 格挡 · 生命 · 敌人 意图 · 生命 · 左下 能量 · A · 手牌 1 … 0 · 右下 E · S · X](./assets/hud.svg)

- 悬停在顶栏下方的遗物上查看说明。小数字可能表示累计次数、剩余次数或倒计时，需对照触发条件。

- 战斗中左下角圆球显示可用能量，血条旁的蓝盾显示当前格挡。悬停在血条下方的状态图标上，查看数值或持续回合数。

- 敌人头顶的意图预告下次行动，伤害已计入当前修正。切换姿态或施加虚弱后重新读取。
