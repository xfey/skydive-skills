---
name: minecraft-hunger-saturation
title: "饥饿值与饱和度阈值"
description: "根据隐藏的饱和度判断疾跑、回血和饥饿伤害。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["饥饿", "食物", "生存", "饱和度"]
sources:
  - title: "Minecraft Wiki · 饥饿"
    url: "https://zh.minecraft.wiki/w/%E9%A5%A5%E9%A5%BF"
  - title: "Minecraft Wiki · 食物"
    url: "https://zh.minecraft.wiki/w/%E9%A3%9F%E7%89%A9"
---

# 饥饿值与饱和度阈值

10 个完整食物图标代表 **20 点饥饿值**。选中食物并按住使用键进食。多数食物要求至少缺少 1 点。

- 食物还会补充隐藏的饱和度，其上限等于当前饥饿值。疾跑、跳跃和回血会累积消耗度。

- 每累积约 4 点消耗度会先扣除 1 点饱和度，饱和度用尽后才扣饥饿值。饥饿条颤动表示饱和度已耗尽。

![0 · 饥饿伤害 · 6 · 无法疾跑 · 18 · 自然回血 · 20 · 快速回血](./assets/hunger-saturation.svg)

- 只剩 6 点或更少时无法正常疾跑。达到 18 点时，开启自然生命恢复通常每 4 秒回复 1 点生命值。

- Java 版满 20 点且有饱和度时，每半秒尝试快速回血，单次最多 1 点，并通过消耗度动用食物储备。

- 饥饿值为零时，每 4 秒损失 1 点生命值。简单难度最低降至 10 点，普通为 1 点，困难可降至 0 点。和平难度会补充饥饿值。
