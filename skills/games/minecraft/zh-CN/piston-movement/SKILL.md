---
name: minecraft-piston-movement
title: "活塞推动上限与黏性移动"
description: "统计移动方块数并判断回缩时带回的方块。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["活塞", "黏液块", "蜂蜜块", "黏性活塞"]
sources:
  - title: "Minecraft Wiki · 活塞"
    url: "https://zh.minecraft.wiki/w/%E6%B4%BB%E5%A1%9E"
  - title: "Minecraft Wiki · 黏液块"
    url: "https://zh.minecraft.wiki/w/%E9%BB%8F%E6%B6%B2%E5%9D%97"
  - title: "Minecraft Wiki · 蜂蜜块"
    url: "https://zh.minecraft.wiki/w/%E8%9C%82%E8%9C%9C%E5%9D%97"
---

# 活塞推动上限与黏性移动

放置活塞时让木质面朝向待移动方块。供电后活塞头伸出一格，断电后收回。

- 普通活塞把推出的方块留在原地。**黏性活塞**通常会把紧贴伸出面的可移动方块拉回一格。

- 一次最多移动 12 个方块。前方连续 13 个方块或路径中有黑曜石等不可移动方块时无法伸出。

![12 个可移动方块 · 伸出一格 · 13 个可移动方块 · 无法伸出](./assets/piston-movement.svg)

- 黏液块和蜂蜜块会带动附着的可移动方块，侧面分支也计入上限。黏液块与蜂蜜块互不黏连。

- 带釉陶瓦可被推动，但不会黏住黏液块或蜂蜜块。Java 版活塞无法移动普通箱子，基岩版则能移动许多方块实体。

- Java 版中一个红石刻的短脉冲可能让黏性活塞把方块留在前方。需要正常拉回时延长脉冲。基岩版时序不同。
