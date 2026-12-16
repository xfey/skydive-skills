---
name: minecraft-command-coordinates
title: "绝对、相对与局部坐标"
description: "选择固定位置、世界轴偏移或随视角变化的位移。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["坐标", "命令/execute", "命令", "局部坐标"]
sources:
  - title: "Minecraft Wiki · 坐标"
    url: "https://zh.minecraft.wiki/w/%E5%9D%90%E6%A0%87"
  - title: "Minecraft Wiki · 命令/execute"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/execute"
---

# 绝对、相对与局部坐标

位置参数中三个普通数值表示执行维度内的 **X Y Z**。向东、向上和向南为正方向。

- `~` 引用执行位置的对应轴。`~3 ~ ~-2` 表示向东三格、高度不变、向北两格，不随朝向改变。

- 普通坐标和相对坐标可混用。`~ 80 ~` 将 Y 固定为 80，保留 X 和 Z。命令方块默认以其中心为原点。

![X Y Z · 世界位置 · ~ ~ ~ · 世界轴偏移 · ^ ^ ^ · 左 · 上 · 前](./assets/command-coordinates.svg)

- 局部坐标依次为 `^左 ^上 ^前`。`^ ^ ^5` 沿视线前进五格，包含俯仰角。首项负值表示向右。

- 三项必须同时用脱字符，单独的脱字符表示零。在玩家聊天栏执行 `/execute rotated ~ 0 run tp @s ^ ^ ^2` 可沿水平方向前移。

- 玩家位置通常以脚为基准。`execute anchored eyes` 可将局部坐标锚点设为眼睛。仅指定目标选择器不会移动命令原点。
