---
name: slay-the-spire-ironclad-strength
title: "铁甲战士的力量与生命支出"
description: "按攻击段数衡量力量收益，分开计算即时失血和后续回复。"
app: slay-the-spire
app_name: "Slay the Spire"
app_version: "2.3"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["铁甲战士", "力量", "燃烧之血", "祭品"]
sources:
  - {title: "Slay the Spire Wiki · Ironclad", url: "https://slay-the-spire.fandom.com/wiki/Ironclad"}
  - {title: "Slay the Spire Wiki · Heavy Blade", url: "https://slay-the-spire.fandom.com/wiki/Heavy_Blade"}
  - {title: "Slay the Spire Wiki · Offering", url: "https://slay-the-spire.fandom.com/wiki/Offering"}
  - {title: "Slay the Spire Wiki · Burning Blood", url: "https://slay-the-spire.fandom.com/wiki/Burning_Blood"}
  - {title: "Slay the Spire Wiki · Reaper", url: "https://slay-the-spire.fandom.com/wiki/Reaper"}
---

# 铁甲战士的力量与生命支出

悬停查看血条下的力量，瞄准时读取修正后伤害。普通多段攻击每段先加力量，再计算虚弱与易伤。

- 3 力量下三段攻击在倍率前共多 9 点。重刃为 **14＋3 × 力量**，升级后为 **14＋5 × 力量**。

- 突破极限使当前力量翻倍。活动肌肉临时增加力量，回合末扣减量固定，翻倍后可能留下额外力量。

![力量 +3 额外攻击伤害 · 普通单段 +3 · 普通三段 +9 · 重刃+ +15 · 燃烧之血 战后回复 6](./assets/ironclad-strength.svg)

- **祭品**失去 6 点生命，获得 2 能量并抽三张，升级后抽五张。格挡无法代付，使用前核对当前生命。

- 仍持有**燃烧之血**时战后回复 6 点生命。它救不了致命支出。若花能量启动导致多挨一次攻击，也需计入。

- 死亡收割按各目标未格挡的伤害回复生命。力量、易伤可提高回复量，敌人格挡会减少收益，绽放印记使治疗失效。
