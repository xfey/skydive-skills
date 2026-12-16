---
name: minecraft-hud
title: "游戏界面与经验条"
description: "对照快捷栏周围的生命值、护甲值、饥饿值与经验进度。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["平视显示器", "经验", "生命值", "HUD"]
sources:
  - title: "Minecraft Wiki · 平视显示器"
    url: "https://zh.minecraft.wiki/w/%E5%B9%B3%E8%A7%86%E6%98%BE%E7%A4%BA%E5%99%A8"
  - title: "Minecraft Wiki · 经验"
    url: "https://zh.minecraft.wiki/w/%E7%BB%8F%E9%AA%8C"
  - title: "Minecraft Wiki · 生命值"
    url: "https://zh.minecraft.wiki/w/%E7%94%9F%E5%91%BD%E5%80%BC"
---

# 游戏界面与经验条

生存模式中，快捷栏高亮格是主手物品。**副手**有物品时显示独立侧格，其位置随惯用手设置改变。

- 通常 10 颗完整红心表示 20 点生命值，半颗心为 1 点。伤害吸收提供的黄心可暂时抵消伤害。

- 护甲图标位于生命条上方。另一侧为 10 个食物图标。水下气泡位于饥饿条上方，骑乘时坐骑生命条可替代饥饿条。

![左侧为护甲值与生命值，右侧为氧气与饥饿值，经验条位于九格快捷栏上方](./assets/hud.svg)

- 绿色数字为当前经验等级，细条表示升到下一级的进度。高等级升级需要更多经验值。

- 从当前等级 `L` 升一级，0–15 级需 `2L + 7` 点，16–30 级需 `5L − 38` 点，31 级起需 `9L − 158` 点。

- `F1` 隐藏或显示界面及手持物品。Mac 必要时加按 `Fn`。在**选项 → 视频设置 → 界面尺寸**调整大小。
