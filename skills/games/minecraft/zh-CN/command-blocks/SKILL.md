---
name: minecraft-command-blocks
title: "命令方块模式与连锁"
description: "设置连锁命令的激活方式、执行方向与成功条件。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["命令方块", "命令/execute", "命令", "条件制约"]
sources:
  - title: "Minecraft Wiki · 命令方块"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4%E6%96%B9%E5%9D%97"
  - title: "Minecraft Wiki · 命令/execute"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/execute"
---

# 命令方块模式与连锁

在创造模式并有管理员权限时，用 `/give @s minecraft:command_block` 获取命令方块并打开。Java 版 1.21.8 专用服务器需要启用命令方块。

- 在**控制台命令**填入一条命令，如 `time query daytime`。开头的斜杠可省略。相对位置以方块为原点，`@s` 需要实体执行者。

- **脉冲**在激活时执行一次，**循环**在激活期间每游戏刻执行，**连锁**在前一个命令方块传递执行时运行。

![脉冲 · 红石控制 · 连锁 · 保持开启 · 连锁 · 条件制约](./assets/command-blocks.svg)

- **红石控制**需要供电，**保持开启**免去供电要求。保持开启的连锁方块仍需等待连锁触发。

- 每个箭头指向下一块。**条件制约**检查正后方命令方块是否执行成功。在拐角处，它可能与实际触发来源不同。

- 点**完成**保存。触发后重新打开，在记录输出开启时查看**上一个输出**。比较器能读取成功次数，最高输出 15。
