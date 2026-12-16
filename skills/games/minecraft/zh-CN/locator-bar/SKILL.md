---
name: minecraft-locator-bar
title: "定位栏与玩家标记"
description: "在经验条所在位置识别方向和相对高度提示。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["定位栏", "平视显示器", "游戏规则", "玩家标记"]
sources:
  - title: "Minecraft Wiki · 定位栏"
    url: "https://zh.minecraft.wiki/w/%E5%AE%9A%E4%BD%8D%E6%A0%8F"
  - title: "Minecraft Wiki · 平视显示器"
    url: "https://zh.minecraft.wiki/w/%E5%B9%B3%E8%A7%86%E6%98%BE%E7%A4%BA%E5%99%A8"
  - title: "Minecraft Wiki · 游戏规则"
    url: "https://zh.minecraft.wiki/w/%E6%B8%B8%E6%88%8F%E8%A7%84%E5%88%99"
---

# 定位栏与玩家标记

Java 版 1.21.8 多人游戏中，追踪到其他玩家时，**定位栏**可替代快捷栏上方的经验进度条。

- 每个彩色标记表示一名玩家的相对方向。转动视角，让目标标记移至中央即可朝向对方。

- 标记上方或下方的小箭头表示对方明显高于或低于你。标记只指示方向，无法读出精确 Y 坐标。

![定位栏的标记指示方向，箭头提示相对高度](./assets/locator-bar.svg)

- 标记形状会随距离改变，用于估计远近。若需定位到具体方块，可核对双方坐标。

- 获得经验后经验条会暂时重新出现。显示定位栏期间，已经积累的经验仍可使用。

- 有命令权限时可用 `/gamerule locatorBar` 查询规则。此版本中将它设为 `false` 可关闭整个世界的定位栏，`true` 则恢复。
