---
name: minecraft-locate-teleport
title: "定位结果与传送目标"
description: "解读定位结果并指定明确的传送目的地。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["命令/locate", "命令/teleport", "命令", "/tp"]
sources:
  - title: "Minecraft Wiki · 命令/locate"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/locate"
  - title: "Minecraft Wiki · 命令/teleport"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/teleport"
---

# 定位结果与传送目标

有命令权限时输入 `/locate` 和空格，再按 `Tab`。Java 版提供 `structure`、`biome` 和 `poi`，分别搜索结构、生物群系与兴趣点。

- `/locate structure minecraft:village_plains` 从执行位置在当前维度搜索。`/locate biome minecraft:cherry_grove` 可查找樱花树林。

- 读取聊天中的 X、Y、Z。部分结果用 `~` 代替未测出的高度。单击坐标可在输入框中生成传送命令建议。

![定位 · X · ~ · Z · 检查 · 确定 Y · 传送 · 确认目标](./assets/locate-teleport.svg)

- `/tp @s 120 80 -45` 将执行玩家传送到给定坐标。应替换为目标数值。相对高度可能沿用当前高度，使玩家落入地形内部。

- `/tp @s Alex` 把自己传送到名为 Alex 的玩家身边。`/tp Alex @s` 则把对方传送过来。目的实体必须唯一。

- 定位其他维度时可用 `/execute in minecraft:the_nether run locate structure minecraft:fortress`。按坐标传送过去时同样要指定该维度。
