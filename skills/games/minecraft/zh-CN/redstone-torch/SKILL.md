---
name: minecraft-redstone-torch
title: "红石火把反相与熄灭"
description: "辨认火把附着方块并排查快速切换导致的熄灭。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["红石火把", "红石电路", "红石", "反相"]
sources:
  - title: "Minecraft Wiki · 红石火把"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E7%81%AB%E6%8A%8A"
  - title: "Minecraft Wiki · 红石电路"
    url: "https://zh.minecraft.wiki/w/%E7%BA%A2%E7%9F%B3%E7%94%B5%E8%B7%AF"
---

# 红石火把反相与熄灭

把红石火把放在导体上方或侧面。**附着方块**是输入端，点亮的火把通常输出 15 级信号。

- 用拉杆或中继器给附着方块充能可使火把熄灭。撤去信号后，火把延迟一红石刻重新点亮。

- 点亮的火把可激活附着面以外的相邻红石线，还能强充能正上方的导体方块。

![输入关闭 · 火把亮 · 15 · 输入开启 · 火把灭 · 0](./assets/redstone-torch.svg)

- 要反相信号，让输入线指向附着方块，从火把另引输出线。侧面的导线接触火把时也可能收到信号。

- Java 版红石火把在 60 游戏刻内熄灭八次可能触发烧毁，出现烟雾和嘶嘶声，暂时停止工作。

- 断开反馈线路或用中继器增加延迟。待火把冷却，若附着方块断电后仍不亮，可提供一次方块更新。
