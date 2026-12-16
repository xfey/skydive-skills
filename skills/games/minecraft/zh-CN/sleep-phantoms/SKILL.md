---
name: minecraft-sleep-phantoms
title: "睡眠比例与幻翼计时"
description: "区分成功入睡、设置重生点与跳过夜晚。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["床", "幻翼", "统计信息", "自上次入眠"]
sources:
  - title: "Minecraft Wiki · 床"
    url: "https://zh.minecraft.wiki/w/%E5%BA%8A"
  - title: "Minecraft Wiki · 幻翼"
    url: "https://zh.minecraft.wiki/w/%E5%B9%BB%E7%BF%BC"
  - title: "Minecraft Wiki · 统计信息"
    url: "https://zh.minecraft.wiki/w/%E7%BB%9F%E8%AE%A1%E4%BF%A1%E6%81%AF"
---

# 睡眠比例与幻翼计时

夜间或雷暴时对主世界的床按使用键。附近有怪物、床已被占用或空间受阻都可能使玩家无法躺下。

- 白天使用床可设置重生点，但不算入睡。Java 版成功躺下就能重置休息计时，即使在天亮前离开也有效。

- 在 **Esc → 统计信息 → 通用 → 自上次入眠**查看时长。死亡也会重置此计时。

![0 · 上床入睡 · 24,000 · 一个游戏日 · 72,000 · 三个游戏日](./assets/sleep-phantoms.svg)

- 连续 72,000 游戏刻未休息后，幻翼才可能成功生成。正常速度下约为一小时，与界面上的天数无直接关系。

- Java 版还会检查黑暗程度、能否看见天空以及是否达到海平面附近或更高位置。清醒越久，生成概率越高。

- `/gamerule playersSleepingPercentage 50` 要求至少一半符合条件的玩家入睡，人数向上取整。`doInsomnia` 单独控制幻翼生成。
