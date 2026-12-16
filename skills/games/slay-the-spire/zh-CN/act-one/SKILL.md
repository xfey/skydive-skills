---
name: slay-the-spire-act-one
title: "第一幕精英触发与首领阈值"
description: "识别激怒、睡眠、晕眩分布、分裂、六连击和形态转换。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["地精大块头", "乐加维林", "哨卫", "六火亡魂", "守护者"]
sources:
  - {title: "Slay the Spire Wiki · Gremlin Nob", url: "https://slay-the-spire.fandom.com/wiki/Gremlin_Nob"}
  - {title: "Slay the Spire Wiki · Lagavulin", url: "https://slay-the-spire.fandom.com/wiki/Lagavulin"}
  - {title: "Slay the Spire Wiki · Sentry", url: "https://slay-the-spire.fandom.com/wiki/Sentry"}
  - {title: "Slay the Spire Wiki · Slime Boss", url: "https://slay-the-spire.fandom.com/wiki/Slime_Boss"}
  - {title: "Slay the Spire Wiki · Hexaghost", url: "https://slay-the-spire.fandom.com/wiki/Hexaghost"}
  - {title: "Slay the Spire Wiki · The Guardian", url: "https://slay-the-spire.fandom.com/wiki/The_Guardian"}
---

# 第一幕精英触发与首领阈值

**地精大块头**开场先强化。血条下出现激怒后，每打一张技能牌它获得 2 力量，进阶 18 起为 3。再出技能前重读已提高的攻击。

- **乐加维林**通常带金属化沉睡最多三回合。打掉生命会提前唤醒它并使它跳过一次行动。破防前可先铺能力，之后的削弱会降低力量和敏捷。

- **哨卫**交替攻击和向弃牌堆塞晕眩。两侧同步，与中间相反。先击杀一侧可拆开双重攻击，施加负面效果前检查人工制品。

![地精大块头 技能牌 → 力量 · 乐加维林 最多睡三回合 · 哨卫 两侧同步 · 史莱姆老大 生命 ≤ 50% 分裂 · 六火亡魂 第二回合六连击 · 守护者 形态转换计数](./assets/act-one.svg)

- **史莱姆老大**生命不高于一半时意图改为分裂。分身各自继承结算时的剩余生命，越过阈值后继续输出可同时削弱两只。

- **六火亡魂**第二回合六连击。确定伤害时，每段基础值为玩家当前生命除以 12 向下取整再加 1。此时降力量收益高，六团火焰亮起预示后续大招。

- **守护者**的形态转换计数归零时切换形态并获得 20 格挡。锋利外壳按每张攻击牌反击，多段牌也只触发一次，可用格挡抵消。
