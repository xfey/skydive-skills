---
name: balatro-copy-jokers
title: "蓝图与头脑风暴的复制时机"
description: "串联兼容的小丑牌，在选择盲注、出牌和回合结束时切换复制对象。"
app: balatro
app_name: "Balatro"
app_version: "1.0.1o"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["蓝图", "头脑风暴", "哑剧演员", "窃贼"]
sources:
  - title: "Balatro Wiki · Blueprint"
    url: "https://balatrowiki.org/w/Blueprint"
  - title: "Balatro Wiki · Brainstorm"
    url: "https://balatrowiki.org/w/Brainstorm"
---

# 蓝图与头脑风暴的复制时机

把**蓝图**拖到目标紧左侧。**头脑风暴**无论相隔几张，都读取最左侧小丑牌。悬停复制牌查看兼容性。

- 从左到右排成蓝图、目标、头脑风暴。头脑风暴复制蓝图，蓝图复制目标，合计三份能力。循环指向而没有实际目标时无效。

- 复制的是兼容效果的当前数值，版本、贴纸和被动牌型规则不会跟着复制。复制成长型加成也不代表原牌成长两次。

![复制链 • 一个目标，三份效果 · 蓝图 读取第 2 位 · 目标 ×3 · 头脑风暴 读取第 1 位 · 选择盲注 窃贼 → 出牌 ×3 小丑牌 → 回合结束 哑剧演员](./assets/copy-jokers.svg)

- 点盲注的**选择**前先对准窃贼，失去弃牌次数时再多得 3 次出牌。发牌后转向计分或重复触发类小丑牌。

- 点**出牌**会锁定本手计分顺序。兼容的 ×3 效果被复制两次且三份都满足条件时，合计 3³ = ×27。

- 制胜手计分动画期间，在回合结束检查前把复制对象换成哑剧演员，可额外触发手里的黄金牌或蓝色蜡封。调低游戏速度便于操作，到结算画面就晚了。
