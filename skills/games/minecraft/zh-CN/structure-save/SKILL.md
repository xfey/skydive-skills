---
name: minecraft-structure-save
title: "结构边界与保存"
description: "设置相对原点、测量含边界的区域并保存命名结构。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["结构方块", "结构文件格式", "命令", "角落模式"]
sources:
  - title: "Minecraft Wiki · 结构方块"
    url: "https://zh.minecraft.wiki/w/%E7%BB%93%E6%9E%84%E6%96%B9%E5%9D%97"
  - title: "Minecraft Wiki · 结构文件格式"
    url: "https://zh.minecraft.wiki/w/%E7%BB%93%E6%9E%84%E6%96%87%E4%BB%B6%E6%A0%BC%E5%BC%8F"
---

# 结构边界与保存

在创造模式且有管理员权限时输入 `/give @s minecraft:structure_block`。打开方块并点击模式按钮切换到**保存模式**。

- 输入 `demo:room` 等小写 ID。**相对位置**表示区域最小坐标角相对结构方块的 X、Y、Z 偏移。

- **结构大小**填方块数量，Java 版每轴最多 48 格。偏移 `1 0 1`、大小 `5 3 5` 时，局部 X 和 Z 为 1 至 5，Y 为 0 至 2。

![偏移 · 1   0   1 · 大小 · 5   3   5 · 末格 · 5   2   5](./assets/structure-save.svg)

- 自动测量时，在两个相对角的外侧分别放同名的**角落模式**结构方块。回到保存模式点**探测**，测量两者之间的空间。

- 检查轮廓，按需切换**包括实体**以包含物品展示框等实体。结构空位会保留目标方块，保存的空气则可能清除目标方块。

- 点**保存**写入结构文件。**完成**只保存方块设置。若无需复制保存用的结构方块，应将它放在选区外。
