---
name: minecraft-tool-durability
title: "耐久度提示与经验修补"
description: "读取剩余耐久度，判断哪件受损物品获得经验修补。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["耐久度", "经验修补", "耐久", "F3+H"]
sources:
  - title: "Minecraft Wiki · 耐久度"
    url: "https://zh.minecraft.wiki/w/%E8%80%90%E4%B9%85%E5%BA%A6"
  - title: "Minecraft Wiki · 经验修补"
    url: "https://zh.minecraft.wiki/w/%E7%BB%8F%E9%AA%8C%E4%BF%AE%E8%A1%A5"
  - title: "Minecraft Wiki · 耐久"
    url: "https://zh.minecraft.wiki/w/%E8%80%90%E4%B9%85"
---

# 耐久度提示与经验修补

Java 版按 `F3+H` 切换高级提示框，Mac 顶排为媒体键时加按 `Fn`。按 `E` 后悬停在受损工具上查看剩余和最大耐久度。

- 图标下的耐久条由绿向红缩短，修满时通常隐藏。不同动作消耗的耐久度可能不同。

- 大多数工具带有 `L` 级耐久魔咒时，每点耐久实际被消耗的概率是 `1 ÷ (L + 1)`。盔甲另有概率规则。

![经验球 · 5 点经验 · 经验修补 · 每点修复 2 点 · 修复 · 最多 10 点耐久](./assets/tool-durability.svg)

- 经验修补利用拾取的经验球，每点经验修复两点耐久度。五点经验最多可修复十点耐久度。

- 仅主手、副手和已穿戴盔甲槽内带经验修补的受损装备参与。未选中的快捷栏工具不参与。

- 多件符合条件的装备随机选取。仅装备目标受损物品可集中修复。剩余经验可用于其他适用装备或进入经验条。
