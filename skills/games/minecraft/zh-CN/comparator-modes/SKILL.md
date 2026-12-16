---
name: minecraft-comparator-modes
title: "红石比较与减法模式"
description: "根据后端信号和较强的侧面信号计算输出。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["红石比较器", "红石电路", "红石", "减法模式"]
sources:
  - title: "Minecraft Wiki · 红石比较器"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E6%AF%94%E8%BE%83%E5%99%A8"
  - title: "Minecraft Wiki · 红石电路"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E7%94%B5%E8%B7%AF"
---

# 红石比较与减法模式

放置**红石比较器**，两支火把一侧是后端，单支一侧是前端。按使用键切换前端火把的明灭。

- 设后端强度为 `R`，两个侧面强度的较大值为 `S`。两侧输入 3 和 6 时，`S = 6`。

- **比较模式**下前端火把降低且熄灭。`R ≥ S` 时输出 `R`，否则为零。相等时后端信号通过。

![比较 · R ≥ S · 9 与 6 → 9 · 减法 · R − S · 9 与 6 → 3](./assets/comparator-modes.svg)

- **减法模式**下前端火把升起并点亮。输出为 `max(R − S, 0)`，此时相等会输出零。

- 没有侧面信号时，两种模式都保持后端强度，不会增强信号。比较器通常延迟一红石刻响应。

- 在正前方第一格红石线读数。后续红石线会衰减，测量前插入中继器则会把正信号变成 15。
