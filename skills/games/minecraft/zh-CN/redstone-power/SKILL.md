---
name: minecraft-redstone-power
title: "红石线强度与方块充能"
description: "追踪信号衰减，区分方块的强充能与弱充能。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["红石电路", "红石粉", "红石", "强充能"]
sources:
  - title: "Minecraft Wiki · 红石电路"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E7%94%B5%E8%B7%AF"
  - title: "Minecraft Wiki · 红石粉"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E7%B2%89"
---

# 红石线强度与方块充能

在有支撑的表面放置红石粉形成红石线。**0** 表示关闭，**15** 表示满强度。拉杆可为相邻红石线提供 15 级信号。

- 每多经过一格红石线衰减一级。首格为 15 时，第十五格为 1，第十六格为 0。

- Java 版按 `F3` 并指向红石线，查看 `power` 属性。对孤立红石线按使用键可切换点状和十字形，改变水平连接。

![第 1 至 16 格红石线的信号从 15 逐格降至 0](./assets/redstone-power.svg)

- 红石中继器朝向红石导体输出，可使其**强充能**。该方块既能激活相邻红石线，也能激活附近机械元件。

- 有信号的红石线指向导体，使其**弱充能**。该导体可激活相邻机械元件或中继器，但无法直接点亮另一段红石线。

- 充能不能沿任意一排实体方块逐格传递。检查红石线朝向以及中间方块能否导电。
