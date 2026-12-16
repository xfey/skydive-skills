---
name: minecraft-hopper-transfer
title: "漏斗朝向与锁定"
description: "区分漏斗自身的传输与相邻漏斗的推入和抽取。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["漏斗", "红石电路", "红石", "锁定"]
sources:
  - title: "Minecraft Wiki · 漏斗"
    url: "https://zh.minecraft.wiki/w/%E6%BC%8F%E6%96%97"
  - title: "Minecraft Wiki · 红石电路"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E7%94%B5%E8%B7%AF"
---

# 漏斗朝向与锁定

潜行时对容器放置**漏斗**可避免打开容器。窄口朝向目标，可以侧向或向下。

- 打开漏斗查看五个槽位。漏斗从正上方的容器抽取物品，或在没有阻挡时收集吸取范围内的掉落物。

- 启用的漏斗向窄口所对的容器推送物品。侧向漏斗仍从上方抽取，不能从旁边的箱子抽取。

![上方 · 向下抽取 · 漏斗 · 5 个槽位 · 窄口 · 推入目标](./assets/hopper-transfer.svg)

- 容器间通常每次转移一个物品，冷却 8 游戏刻，约每秒 2.5 个。地面掉落物可整组进入。

- 用红石为漏斗供电会锁住自身的推送、抽取与收集。Java 版目标方块信息中锁定时显示 `enabled: false`。

- 其他漏斗仍能向锁定漏斗推入或从中抽取。要阻断竖直出口，还要控制下方负责抽取的漏斗。
