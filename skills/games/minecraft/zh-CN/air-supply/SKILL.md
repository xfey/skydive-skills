---
name: minecraft-air-supply
title: "氧气泡与换气"
description: "判断潜水时长，区分补气与延长呼吸时间。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["溺水", "水下呼吸（魔咒）", "水下呼吸（状态效果）", "氧气"]
sources:
  - title: "Minecraft Wiki · 溺水"
    url: "https://zh.minecraft.wiki/w/%E6%BA%BA%E6%B0%B4"
  - title: "Minecraft Wiki · 水下呼吸（魔咒）"
    url: "https://zh.minecraft.wiki/w/%E6%B0%B4%E4%B8%8B%E5%91%BC%E5%90%B8%EF%BC%88%E9%AD%94%E5%92%92%EF%BC%89"
  - title: "Minecraft Wiki · 水下呼吸（状态效果）"
    url: "https://zh.minecraft.wiki/w/%E6%B0%B4%E4%B8%8B%E5%91%BC%E5%90%B8%EF%BC%88%E7%8A%B6%E6%80%81%E6%95%88%E6%9E%9C%EF%BC%89"
---

# 氧气泡与换气

眼睛没入水中后观察饥饿条上方的气泡。正常满氧为 **300 游戏刻**，每秒 20 刻时约为 15 秒。

- 氧气耗尽后继续潜水，通常每秒损失 2 点生命值。单靠护甲值无法减免溺水伤害。

- 让眼睛露出水面接触空气。Java 版每游戏刻恢复 4 点氧气，从零补满约需 3.75 秒。

![300 · 氧气充足 · 0 · 潜水 15 秒 · 每刻 +4 · 水面换气](./assets/air-supply.svg)

- 头盔的**水下呼吸**魔咒会随机跳过氧气消耗。每级平均延长约 15 秒，实际以最后的气泡为准。

- **水下呼吸**状态效果可阻止正常水下耗氧，在 `E` 界面查看剩余时间。**水下速掘**影响的是挖掘速度。

- 气泡柱能补气。灵魂沙将实体向上推，岩浆块把实体往下拉，换气时注意移动方向。
