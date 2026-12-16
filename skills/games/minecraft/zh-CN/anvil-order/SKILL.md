---
name: minecraft-anvil-order
title: "铁砧合并顺序与累积惩罚"
description: "比较合并方向并计算下一次操作的累积惩罚。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["铁砧机制", "附魔书", "装备", "累积惩罚"]
sources:
  - title: "Minecraft Wiki · 铁砧机制"
    url: "https://zh.minecraft.wiki/w/%E9%93%81%E7%A0%A7%E6%9C%BA%E5%88%B6"
  - title: "Minecraft Wiki · 附魔书"
    url: "https://zh.minecraft.wiki/w/%E9%99%84%E9%AD%94%E4%B9%A6"
---

# 铁砧合并顺序与累积惩罚

在铁砧中，**左侧**物品保留，**右侧**物品提供魔咒。合并两本书前交换左右位置，比较花费和结果。

- 同级魔咒合并提升一级，最高不超过上限。不同等级通常取较高者。已有精准采集时，时运等冲突魔咒可能无法加入。

- 新物品的累积惩罚为 0。除单独更名外，产物的惩罚为 `2 × max(左侧惩罚, 右侧惩罚) + 1`。

![四个新物品两两合并，累积惩罚各为 1，再合并后为 3](./assets/anvil-order.svg)

- 当前花费包括**双方**惩罚及操作费用。惩罚分别为 3 和 7 时，本次额外付 10 级，产物惩罚为 15。

- 四本新书先两两合并再合并，最终惩罚为 3。把另外三本依次加到第一本上，最终惩罚为 7。

- 两两合并可减缓惩罚增长。反复转移高价魔咒也会增加费用，需核对产物提示及每步是否超过生存模式的 39 级上限。
