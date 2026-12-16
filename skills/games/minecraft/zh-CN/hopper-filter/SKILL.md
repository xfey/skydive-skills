---
name: minecraft-hopper-filter
title: "漏斗分类器阈值"
description: "设置五格过滤漏斗，让信号从二级升至三级。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["漏斗", "红石比较器", "教程/漏斗", "物品分类器"]
sources:
  - title: "Minecraft Wiki · 漏斗"
    url: "https://zh.minecraft.wiki/w/%E6%BC%8F%E6%96%97"
  - title: "Minecraft Wiki · 红石比较器"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E6%AF%94%E8%BE%83%E5%99%A8"
  - title: "Minecraft Wiki · 教程/漏斗"
    url: "https://zh.minecraft.wiki/w/%E6%95%99%E7%A8%8B/%E6%BC%8F%E6%96%97"
---

# 漏斗分类器阈值

在启用的过滤漏斗上方铺设输送漏斗线。过滤漏斗侧向对准非容器方块，下方放朝向储存箱的抽取漏斗。

- 处理堆叠上限 64 的物品时，过滤漏斗首格放 **41 个目标物品**。其余每格各放一个改名且上限为 64 的填充物，输送线中不要混入同名填充物。

- 用比较器读取过滤漏斗。合计 45 个时信号为 2，再进入一个目标物品后共 46 个，信号变为 3。

![41 个目标物品加 4 个填充物输出 2，再加 1 个目标物品输出 3](./assets/hopper-filter.svg)

- 从比较器引出三格红石线，只有强度 3 才点亮第三格。在末端接中继器给红石火把的附着方块充能，平时由火把锁定抽取漏斗。

- 达到 46 个时火把熄灭，下方漏斗从首格抽取一个。回到 45 个时火把重新点亮并锁定。火把不能同时锁住过滤漏斗。

- 首格满载加四个填充物也只有 68 个，仍输出 3。不同堆叠上限会改变阈值，41 个的配置要求所有物品上限均为 64。
