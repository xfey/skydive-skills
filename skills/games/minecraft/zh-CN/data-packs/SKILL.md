---
name: minecraft-data-packs
title: "数据包选择与重载"
description: "启用世界数据，查看包顺序并刷新函数或配方。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["数据包", "命令/datapack", "命令/reload", "/reload"]
sources:
  - title: "Minecraft Wiki · 数据包"
    url: "https://zh.minecraft.wiki/w/%E6%95%B0%E6%8D%AE%E5%8C%85"
  - title: "Minecraft Wiki · 命令/datapack"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/datapack"
  - title: "Minecraft Wiki · 命令/reload"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4/reload"
---

# 数据包选择与重载

在**创建新的世界 → 更多 → 数据包**中拖入 ZIP 或文件夹。把图标从**可用**移到**已选**，再点**完成**。

- `pack.mcmeta` 和 `data` 并列放在根目录。Java 版 1.21.8 使用单数目录名，如 `data/example/function` 和 `data/example/recipe`。

- 已有本地存档可从**单人游戏 → 编辑 → 打开世界文件夹**进入 `datapacks`。多人游戏由服务器管理这些文件。

![世界文件夹 · datapacks · 包根目录 · pack.mcmeta + data · 重载 · /reload](./assets/data-packs.svg)

- 有权限时执行 `/reload`，用 `/datapack list enabled` 或 `/datapack list available` 检查列表。按 `Tab` 补全带引号的包名。

- `/datapack enable "file/example" last` 让文件夹包最后加载，同名配方优先采用此包。包名换成补全列表给出的实际 ID。

- `/datapack disable` 后接包 ID。重载可更新函数和配方。世界生成改动可能需要重进或新建世界，已有区块不会自动重生成。
