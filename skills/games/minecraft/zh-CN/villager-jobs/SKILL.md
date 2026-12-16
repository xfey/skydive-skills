---
name: minecraft-villager-jobs
title: "工作站点与交易锁定"
description: "识别职业对应的工作站点，判断交易何时固定。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["村民", "交易", "工作站点方块", "交易锁定"]
sources:
  - title: "Minecraft Wiki · 村民"
    url: "https://zh.minecraft.wiki/w/%E6%9D%91%E6%B0%91"
  - title: "Minecraft Wiki · 交易"
    url: "https://zh.minecraft.wiki/w/%E4%BA%A4%E6%98%93"
  - title: "Minecraft Wiki · 工作站点方块"
    url: "https://zh.minecraft.wiki/w/%E5%B7%A5%E4%BD%9C%E7%AB%99%E7%82%B9%E6%96%B9%E5%9D%97"
---

# 工作站点与交易锁定

对成年村民按使用键打开**交易**。顶部显示职业与等级。失业村民能认领工作站点，傻子村民不能就业。

- 讲台对应图书管理员，堆肥桶对应农民，酿造台对应牧师。认领工作站点时可观察绿色粒子。

- 高炉对应盔甲匠，锻造台对应工具匠，砂轮对应武器匠。附近多名村民可能争用同一方块。

![失业 · 认领站点 · 新手 · 预览交易 · 首次成交 · 职业锁定](./assets/villager-jobs.svg)

- 尚未成交时，可在工作时间移走其认领的方块，等村民失业后重新放置，初始交易可能改变。

- 第一次取走交易产物就会锁定村民的职业和现有交易。仅查看列表仍可改变职业。

- 已交易的村民可认领同类型的新站点补货。失去原方块不会清除锁定的交易。
