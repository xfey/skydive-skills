---
name: minecraft-observer
title: "侦测器朝向与脉冲时序"
description: "确定侦测面朝向并追踪 Java 版两游戏刻的输出脉冲。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["侦测器", "红石电路", "红石", "脉冲"]
sources:
  - title: "Minecraft Wiki · 侦测器"
    url: "https://zh.minecraft.wiki/w/%E4%BE%A6%E6%B5%8B%E5%99%A8"
  - title: "Minecraft Wiki · 红石电路"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E7%94%B5%E8%B7%AF"
---

# 侦测器朝向与脉冲时序

放置**侦测器**，让脸部纹理朝向要监测的方块。另一端的红点是输出端。

- 侦测器只监测脸部正前方紧邻的一格。顶部箭头指向输出端。

- Java 版中，作物生长、拉杆切换等方块状态变化会触发脉冲。开启和关闭两次变化都可触发。

![侦测器在第 2 至第 4 游戏刻之间输出 15 级信号](./assets/observer.svg)

- 延迟两游戏刻后，输出以 15 级维持两游戏刻，再降至 0，即一个红石刻的脉冲。

- 等待或输出脉冲期间的快速变化可能合并。让输出接入较长延迟的中继器，可延长单个脉冲。

- 容器内物品变化通常要用比较器读取。基岩版侦测的更新类型不同，脉冲表现可能与 Java 版有差异。
