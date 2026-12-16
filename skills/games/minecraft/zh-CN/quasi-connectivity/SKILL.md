---
name: minecraft-quasi-connectivity
title: "半连接性与方块更新"
description: "排查只在相邻方块更新后才动作的 Java 版活塞。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["半连接性", "活塞", "红石", "方块更新"]
sources:
  - title: "Minecraft Wiki · 半连接性"
    url: "https://zh.minecraft.wiki/w/%E5%8D%8A%E8%BF%9E%E6%8E%A5%E6%80%A7"
  - title: "Minecraft Wiki · 活塞"
    url: "https://zh.minecraft.wiki/w/%E6%B4%BB%E5%A1%9E"
---

# 半连接性与方块更新

Java 版中，若活塞底座**正上方一格**满足激活条件，即便那格是空气，活塞也可能被激活。

- 在底座上方两格放红石块，中间留空气。上方空格紧邻电源，底座本身没有紧邻电源。

- 活塞仍需收到更新才会判断状态。在底座旁放置或移除方块即可提供更新。

![Y + 2 · 红石块 · Y + 1 · 邻接电源的空气 · Y · 活塞 · 需要更新](./assets/quasi-connectivity.svg)

- 移走远处电源后，活塞也可能保持伸出直到再次更新。活塞看似卡住时检查正上方与斜上方。

- Java 版投掷器与发射器也具有这种特性。其他红石元件并非都能从上方额外位置激活。

- 基岩版没有 Java 版的半连接性。需要直接输入时，可让中继器指向底座，使信号变化同时更新底座。
