---
name: minecraft-lan-game
title: "局域网联机与权限"
description: "设置访客模式、端口和当次联机的命令权限。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["多人游戏", "联机", "世界", "对局域网开放"]
sources:
  - title: "Minecraft Wiki · 多人游戏"
    url: "https://zh.minecraft.wiki/w/%E5%A4%9A%E4%BA%BA%E6%B8%B8%E6%88%8F"
  - title: "Minecraft Wiki · 联机"
    url: "https://zh.minecraft.wiki/w/%E8%81%94%E6%9C%BA"
---

# 局域网联机与权限

在单人世界按 **Esc → 对局域网开放**。为其他玩家设置的游戏模式决定访客进入时的模式。

- 即使创建时关闭了命令，也能用**允许命令**在本次联机启用。开启前需考虑哪些玩家能加入。

- **端口号**留空可自动选择，也可填写空闲端口。点击**创建局域网世界**后，聊天栏会显示端口。

![房主 · 对局域网开放 · 聊天栏 · 端口号 · 访客 · 直接连接](./assets/lan-game.svg)

- 同一网络内的另一台 Java 版客户端打开**多人游戏**，等待局域网条目出现。游戏版本需与房主一致。

- 若未自动发现，点**直接连接**，填写房主的局域网地址和公布的端口，例如 `192.168.1.8:51234`。

- 开放后游戏菜单无法暂停世界。保存并退出会结束联机。重新单人进入时恢复存档的命令设置。
