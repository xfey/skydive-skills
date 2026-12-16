---
name: lol-ward-pings
title: "敌方视野信号、眼位计时与视野请求"
description: "标记刚放下的敌方守卫，区分眼位计时与插眼请求。"
app: league-of-legends
app_name: "League of Legends"
app_version: "Live"
category: games
lang: zh-CN
os: [macos, windows]
tags: ["界面信号","敌方视野","需要视野","眼位计时","H"]
sources:
  - title: "Ping · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Ping"
  - title: "Ward · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Ward"
  - title: "Controls and Hotkeys/Click to Move · League of Legends Wiki"
    url: "https://wiki.leagueoflegends.com/en-us/Controls_and_Hotkeys/Click_to_Move"
---

# 敌方视野信号、眼位计时与视野请求

标记刚放下的敌方守卫，区分眼位计时与插眼请求。

1. 当前 Mac 和 Windows 鼠标移动布局下，光标指向插眼处按 H 标记敌方视野。自定义键位可到“Esc → 热键 → 交流”核对。

2. 独立的视野信号轮盘已移除。现在按 G 后左键向左上拖动表示敌方视野，向左下拖动表示需要视野。

![H · 敌方视野 · 标记落点 · 跟踪计时 · G ↙ 需要视野 · 请求插眼 · 标记入口](./assets/ward-pings.svg)

3. 敌方插眼后 10 秒内在落点附近发信号。有效标记或攻击可记录眼位，并有一次发现守卫的金币奖励。

4. 眼位计时估算剩余时间。直接看到眼时计时可能隐藏，敌方在暗处顶掉旧眼后原标记也可能暂留。

5. “需要视野”标记会在附近插眼后或到期时消失。再次发送会移动自己的请求位置。标记无法照出敌人。
