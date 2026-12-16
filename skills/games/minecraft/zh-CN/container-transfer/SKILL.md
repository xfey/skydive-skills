---
name: minecraft-container-transfer
title: "快速移动与同类转移"
description: "在容器、装备栏和工作方块槽位间转移整组物品。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["物品栏", "箱子", "控制", "Shift+单击"]
sources:
  - title: "Minecraft Wiki · 物品栏"
    url: "https://zh.minecraft.wiki/w/%E7%89%A9%E5%93%81%E6%A0%8F"
  - title: "Minecraft Wiki · 箱子"
    url: "https://zh.minecraft.wiki/w/%E7%AE%B1%E5%AD%90"
  - title: "Minecraft Wiki · 控制"
    url: "https://zh.minecraft.wiki/w/%E6%8E%A7%E5%88%B6"
---

# 快速移动与同类转移

用**使用物品/放置方块**键（默认右键）打开箱子。上方为箱内空间，下方为玩家的 27 格物品栏和 9 格快捷栏。

- 按 `Shift+单击` 把一组物品移到对面。通常先补满能合并的物品堆，再占用空格。

- 要批量移动同类物品，先拿起一件物品，再按住 `Shift`，用左键双击来源一侧要转移的物品堆。

![Shift + 单击 · 转移一组 · Shift + 双击 · 转移同类各组](./assets/container-transfer.svg)

- 光标上原有的物品仍留在手中。目标空间不足时，多余物品留在来源一侧。

- 只打开玩家物品栏时，快速移动通常在背包和快捷栏之间切换。可穿戴装备会优先进入对应的空盔甲槽。

- 工作方块会按槽位规则分配。熔炉燃料进入下格，原料进入上格。按住 Shift 单击合成结果可能一次消耗多份材料。
