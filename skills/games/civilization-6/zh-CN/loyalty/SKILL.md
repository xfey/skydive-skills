---
name: civ6-loyalty
title: "忠诚度压力、叛乱与自由城市"
description: "估算叛乱时间，分辨压力、占领与总督效果。"
app: civilization-6
app_name: "文明 VI"
app_version: "风云变幻"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["忠诚度", "自由城市", "总督", "压力"]
sources:
  - title: "文明百科 · 忠诚度"
    url: "https://www.civilopedia.net/zh-CN/gathering-storm/concepts/loyalty_1/"
  - title: "文明百科 · 自由城市"
    url: "https://www.civilopedia.net/zh-CN/gathering-storm/concepts/free_cities_1/"
  - title: "文明百科 · 总督"
    url: "https://www.civilopedia.net/zh-CN/gathering-storm/concepts/governors_1/"
---

# 忠诚度压力、叛乱与自由城市

打开**城市详情 → 忠诚度和总督**。读取当前忠诚度（上限100）、净变化与预计叛乱回合。用**滤镜 → 忠诚度**定位来源。

- 公民最远向九格外施压。以人口为基础，距离每增加一格衰减10%。计入首都和时代修正后再比较国内与境外总压力。

- 普通时代10人口城市在四格外贡献6点基础压力，黄金时代为9，黑暗时代为3。公民压力这一项每回合最多使忠诚度变化±20。

![忠诚度40，每回合−8 · 当前 → 40 · 第2回合 → 24 · 第4回合 → 8 · 第5回合 → 0](./assets/loyalty.svg)

- 当前40、每回合−8，若无变化则5回合后叛乱。派遣总督**立即+8**，恰好稳定到净变化为零。特殊能力需等就职。

- 占领城市可驻军抵消占领减益。再查宜居度与创教修正。若已创教，信奉本教的己方城市+3，信奉其他宗教则−3。

- 降至零时城市通常成为**自由城市**。持续的外部压力可促使其日后请求加入。初次叛乱不会直接把城市交给最近的对手。
