---
name: minecraft-fill-regions
title: "填充范围、筛选与外壳"
description: "计算含边界的体积，选择需要替换的已有方块。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["命令/fill", "方块状态", "命令", "/fill"]
sources:
  - title: "Minecraft Wiki · 命令/fill"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/fill"
  - title: "Minecraft Wiki · 方块状态"
    url: "https://zh.minecraft.wiki/w/%E6%96%B9%E5%9D%97%E7%8A%B6%E6%80%81"
---

# 填充范围、筛选与外壳

在 Java 版聊天栏输入 `/fill`，后接两个对角方块坐标和方块 ID。可在 `F3` 的目标方块信息中读取准确坐标。

- 每轴长度为 `abs(终点 − 起点) + 1`。从 `0 64 0` 到 `4 66 2` 含两个端点，体积为 5 × 3 × 3 = 45 格。

- `/fill 0 64 0 4 66 2 minecraft:stone keep` 只填充空气。省略模式通常会替换范围内所有方块。

![outline · 内部保留 · hollow · 内部清空](./assets/fill-regions.svg)

- 在新方块 ID 后加 `replace minecraft:dirt` 可只替换泥土。用 `minecraft:oak_log[axis=x]` 等方块状态指定新朝向。

- `outline` 改变边界并保留内部，`hollow` 还会把内部清为空气。`destroy` 破坏旧方块并按规则生成掉落物。

- Java 版 1.21.8 的 `commandModificationBlockLimit` 默认将选区限制为 32,768 格。超限时分割区域，确保两个角都在已加载区块内。
