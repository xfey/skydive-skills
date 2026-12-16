---
name: minecraft-container-signals
title: "比较器容器信号计算"
description: "把混合堆叠数量折算为信号，识别特殊读取规则。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["红石比较器", "漏斗", "红石", "容器占用率"]
sources:
  - title: "Minecraft Wiki · 红石比较器"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E6%AF%94%E8%BE%83%E5%99%A8"
  - title: "Minecraft Wiki · 漏斗"
    url: "https://zh.minecraft.wiki/w/%E6%BC%8F%E6%96%97"
---

# 比较器容器信号计算

把比较器**后端**贴住容器，关闭侧面输入，读取第一格输出红石线。空的普通容器输出 0。

- 每格用数量除以该物品堆叠上限。一件工具、16 个鸡蛋或 64 块石头都算满一格。空格按零计。

- 对**所有**槽位的占用比例求平均。非空普通容器的信号强度为 `1 + floor(14 × 平均值)`。

![全空 · 0 · 五格满一格 · 3 · 半满 · 8 · 全满 · 15](./assets/container-signals.svg)

- 五格漏斗装满一格得到 `1 + floor(14 ÷ 5) = 3`。若全是上限 64 的物品，22 个输出 1，23 个输出 2。

- 大型箱子按 54 格求平均，两侧读数相同。一个不可堆叠物品就贡献一整格。

- 特殊方块另有规则。合成器计算禁用和已有物品的槽位数，堆肥桶输出当前堆肥阶段。
