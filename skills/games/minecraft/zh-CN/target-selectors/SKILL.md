---
name: minecraft-target-selectors
title: "目标选择器与执行上下文"
description: "筛选玩家与实体，区分执行者和执行位置。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["目标选择器", "命令/execute", "命令", "@s"]
sources:
  - title: "Minecraft Wiki · 目标选择器"
    url: "https://zh.minecraft.wiki/w/%E7%9B%AE%E6%A0%87%E9%80%89%E6%8B%A9%E5%99%A8"
  - title: "Minecraft Wiki · 命令/execute"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/execute"
---

# 目标选择器与执行上下文

Java 版命令的目标参数中，`@p` 选取离执行位置最近的玩家，`@a` 选取所有符合条件的玩家。

- `@e` 包括玩家、动物和掉落物等实体。`@e[type=minecraft:item]` 将类型限定为掉落物。

- `@s` 表示执行命令的实体。在玩家聊天栏中就是本人。命令方块默认没有执行实体，需要命令另行指定。

![@p · 最近玩家 · @a · 所有玩家 · @e · 实体 · @s · 执行实体](./assets/target-selectors.svg)

- `@a[distance=..10]` 选取十格内的玩家，包含边界。`distance=3..10` 还会排除距离小于三格的玩家。

- `@e[type=minecraft:cow,sort=nearest,limit=1]` 选取最近的一头牛。限制无默认顺序的选择器数量时，应同时指定排序方式。

- `/execute as @a at @s run say hello` 以每名玩家的身份在各自所在位置执行一次。`as` 改变身份，`at` 采用目标的位置、朝向与维度。
