---
name: minecraft-game-rules
title: "游戏规则查询与修改"
description: "查询现值并区分布尔开关与数值限制。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["游戏规则", "命令/gamerule", "命令", "keepInventory"]
sources:
  - title: "Minecraft Wiki · 游戏规则"
    url: "https://zh.minecraft.wiki/w/%E6%B8%B8%E6%88%8F%E8%A7%84%E5%88%99"
  - title: "Minecraft Wiki · 命令/gamerule"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/gamerule"
---

# 游戏规则查询与修改

创建前打开**更多 → 游戏规则**。悬停查看详情，使用开关或数字框。已有世界可在获得权限后使用 `/gamerule`。

- Java 版 **1.21.8** 中输入 `/gamerule keepInventory`，末尾不带值即可查询当前设置。加空格后按 `Tab` 查看可用值。

- `/gamerule keepInventory true` 让玩家死亡时保留物品栏和经验。改成 `false` 影响今后的死亡，无法找回先前掉落物。

![布尔值 · keepInventory true · 整数 · randomTickSpeed 3](./assets/game-rules.svg)

- `/gamerule doDaylightCycle false` 让昼夜更替停在当前时刻。重新设为 `true` 可恢复循环。

- `/gamerule randomTickSpeed 3` 恢复 Java 版默认随机刻速度。它影响作物生长等过程，与全局游戏刻速率分开控制。

- 规则影响世界中的所有玩家。较新的 Java 版采用 `minecraft:keep_inventory` 等新名称。以目标服务器的补全列表为准。
