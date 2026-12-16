---
name: minecraft-portal-linking
title: "下界传送门搜索与坐标换算"
description: "换算水平坐标并比较多个候选传送门。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["下界传送门", "坐标", "导航", "8:1"]
sources:
  - title: "Minecraft Wiki · 下界传送门"
    url: "https://zh.minecraft.wiki/w/%E4%B8%8B%E7%95%8C%E4%BC%A0%E9%80%81%E9%97%A8"
  - title: "Minecraft Wiki · 坐标"
    url: "https://zh.minecraft.wiki/w/%E5%9D%90%E6%A0%87"
---

# 下界传送门搜索与坐标换算

Java 版按 `F3` 记录已激活传送门内部坐标。以紫色传送门方块为参照，避免量到外框。

- 主世界到下界时，**X 和 Z 除以 8**。反向时两者乘 8，保留正负号。Y 按 1:1 计算。

- 主世界 `800 70 −240` 对应下界 `100 70 −30`。可以另选安全高度，但会影响最近传送门的判定。

![主世界 · 除以 8 · 800   70   −240 · 下界 · 乘以 8 · 100   70   −30](./assets/portal-linking.svg)

- Java 版以换算点为中心搜索目标维度。在下界向水平各方向延伸 16 格，在主世界延伸 128 格，形成正方形范围。

- 按三维距离选取最近的有效传送门。若没有候选，游戏会尝试在合适位置新建传送门。

- 每次传送都会重新搜索。返回地点异常时，分别换算两个方向的目标点，连同高度一起与附近传送门比较。
