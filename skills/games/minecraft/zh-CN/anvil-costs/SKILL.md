---
name: minecraft-anvil-costs
title: "铁砧修复、命名与等级上限"
description: "读取预览花费，选择修复材料并判断 40 级限制。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["铁砧", "铁砧机制", "装备", "过于昂贵！"]
sources:
  - title: "Minecraft Wiki · 铁砧"
    url: "https://zh.minecraft.wiki/w/%E9%93%81%E7%A0%A7"
  - title: "Minecraft Wiki · 铁砧机制"
    url: "https://zh.minecraft.wiki/w/%E9%93%81%E7%A0%A7%E6%9C%BA%E5%88%B6"
---

# 铁砧修复、命名与等级上限

打开铁砧的**修复和命名**界面。左侧放目标物品，右侧放适用材料、同种物品或附魔书。

- 每份有效修复材料最多恢复最大耐久度的四分之一。铁砧只消耗预览结果所需的份数。

- 两件同种受损物品合并剩余耐久度，并额外恢复最大耐久度的 12%，以满耐久为限。同时检查产物的魔咒。

![左格 · 目标物品 · 右格 · 材料或附魔书 · 产物 · 支付经验等级](./assets/anvil-costs.svg)

- 编辑顶部文本框可重命名。清空自定义名称可恢复默认名称。更名额外花费 1 级，可和其他操作一起完成。

- 取走产物才扣除绿色数字所示的等级。红色数字表示等级不足。生存模式花费达到 40 级通常会拒绝操作并显示**过于昂贵！**。

- 仅更名保留原累积惩罚，实际花费上限为 39 级。创造模式可绕过通常的花费限制。
