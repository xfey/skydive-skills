---
name: minecraft-stack-splitting
title: "拆分、拖放与收集物品"
description: "判断每格分到的物品数及光标上的余量。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["物品栏", "控制", "物品", "拖动拆分"]
sources:
  - title: "Minecraft Wiki · 物品栏"
    url: "https://zh.minecraft.wiki/w/%E7%89%A9%E5%93%81%E6%A0%8F"
  - title: "Minecraft Wiki · 控制"
    url: "https://zh.minecraft.wiki/w/%E6%8E%A7%E5%88%B6"
---

# 拆分、拖放与收集物品

按 `E` 或打开容器。光标为空时，**左键**拿起整组，**右键**取走一半，奇数向上取整。

- 右击一组 9 个物品，拿起 5 个，留下 4 个。光标持有物品时，右击可放入的槽位放下 1 个。

- 拿起物品后按住**左键拖过**多个空格，再松开。各格均分整数个，余数留在光标上。

![10 个物品拖过三格，左键每格 3 个余 1 个，右键每格 1 个余 7 个](./assets/stack-splitting.svg)

- **右键拖动**每经过一个新格放 1 个，直至放完。同一次拖动重复经过某格不会追加。

- 用左键双击同类物品，从可取出的格子中凑成一整组。物品组件不同可能无法堆叠。

- 快满的格子只接收能放下的数量。创造模式下拿起物品再按中键拖动，可将合适的格子填成整组副本。
