---
name: minecraft-world-saves
title: "世界备份与重建"
description: "区分保存世界进度的备份与沿用种子生成的新世界。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["世界", "单人游戏", "Java版", "备份"]
sources:
  - title: "Minecraft Wiki · 世界"
    url: "https://zh.minecraft.wiki/w/%E4%B8%96%E7%95%8C"
  - title: "Minecraft Wiki · 单人游戏"
    url: "https://zh.minecraft.wiki/w/%E5%8D%95%E4%BA%BA%E6%B8%B8%E6%88%8F"
---

# 世界备份与重建

在**单人游戏**中选中世界并点**编辑**。**进行备份**会在游戏目录的 backups 文件夹中生成世界 ZIP 压缩包。

- **打开备份文件夹**用于查找压缩包。**打开世界文件夹**进入当前存档，内有 `level.dat`、区域及玩家文件。

- 要单独恢复，先退出世界，在 `saves` 下新建文件夹并解压。确保 `level.dat` 直接位于新文件夹内。

![进行备份 · 地形、建筑、玩家数据 · 重建 · 种子与设置](./assets/world-saves.svg)

- 重新进入世界列表。两个文件夹可能显示同一名称，可在**编辑**中修改恢复副本的显示名。

- **重建**会沿用所选世界的设置打开创建界面。改动过的方块和玩家物品栏只保留在原存档中。

- **优化世界**将已保存的区块转换为当前格式。用新版本打开旧世界前，先备份再转换。
