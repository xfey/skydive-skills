---
name: minecraft-crafter
title: "合成器槽位与脉冲"
description: "保留配方空位，用一次脉冲触发一次自动合成。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["合成器", "红石比较器", "合成", "禁用槽位"]
sources:
  - title: "Minecraft Wiki · 合成器"
    url: "https://zh.minecraft.wiki/w/%E5%90%88%E6%88%90%E5%99%A8"
  - title: "Minecraft Wiki · 红石比较器"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E6%AF%94%E8%BE%83%E5%99%A8"
---

# 合成器槽位与脉冲

打开**合成器**，光标为空时单击空格将其禁用。再次单击可重新启用。

- 禁用配方中必须留空的格子。合成木棍时只留上下相邻两格装木板。右侧槽位预览产物。

- 漏斗跳过禁用格，按从左到右、从上到下的顺序先填空格，再优先补充较少的同类物品堆。不同材料需控制送入顺序。

![两格木板纵向排列，禁用其余七格，合成四根木棍](./assets/crafter.svg)

- 红石比较器为每个有物品或被禁用的格子计 1 点。禁用七格并填入两格时输出 9，即使配方无效也一样。

- 红石信号从无到有后，延迟 4 游戏刻合成一次。下次触发前先断电，持续供电不会连续合成。

- 让正面开口朝向容器以送入产物和剩余物品。前方为空时会将它们抛出。
