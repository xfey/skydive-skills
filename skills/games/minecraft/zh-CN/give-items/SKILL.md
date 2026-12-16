---
name: minecraft-give-items
title: "给予物品数量与组件"
description: "用 Java 版语法指定物品 ID、数量与组件值。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["命令/give", "数据组件", "命令", "/give"]
sources:
  - title: "Minecraft Wiki · 命令/give"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/give"
  - title: "Minecraft Wiki · 数据组件"
    url: "https://zh.minecraft.wiki/w/%E6%95%B0%E6%8D%AE%E7%BB%84%E4%BB%B6"
---

# 给予物品数量与组件

有权限时在聊天中输入 `/give @s minecraft:stone 32`。参数依次为接收者、物品和可选正整数数量，默认数量为一。

- `@s` 指输入命令的玩家。`@a` 让每个玩家都获得指定数量。命令方块可用 `@p` 选择离它最近的玩家。

- 按 `Tab` 补全 ID。Java 版按 `F3+H` 开启高级提示框，悬停在物品上查看带命名空间的 ID。Mac 必要时加按 `Fn`。

![接收者 · @s · 物品 · minecraft:stone · 数量 · 32](./assets/give-items.svg)

- Java 版 1.21.8 的组件放在紧接 ID 的方括号内。`/give @s minecraft:diamond_pickaxe[minecraft:damage=10] 1` 给予损失了 10 点耐久度的工具。

- 多项组件用逗号分隔，右方括号后空一格再写数量。即使物品类型相同，组件不同也可能无法堆叠。

- 物品栏装不下的部分可能掉在接收者脚边。基岩版物品数据采用不同的参数格式。
