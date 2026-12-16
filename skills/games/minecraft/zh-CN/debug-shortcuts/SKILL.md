---
name: minecraft-debug-shortcuts
title: "区块边界、判定箱与重载"
description: "区分叠加显示、客户端重载与游戏模式切换器。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["调试屏幕", "区块", "判定箱", "F3+G"]
sources:
  - title: "Minecraft Wiki · 调试屏幕"
    url: "https://zh.minecraft.wiki/w/%E8%B0%83%E8%AF%95%E5%B1%8F%E5%B9%95"
  - title: "Minecraft Wiki · 区块"
    url: "https://zh.minecraft.wiki/w/%E5%8C%BA%E5%9D%97"
  - title: "Minecraft Wiki · 判定箱"
    url: "https://zh.minecraft.wiki/w/%E5%88%A4%E5%AE%9A%E7%AE%B1"
---

# 区块边界、判定箱与重载

按住 `F3` 轻按 `Q` 查看 Java 版快捷键列表。macOS 顶排按键控制系统功能时同时按住 `Fn`。

- `F3+G` 切换区块边界。每个区块水平占 16×16 格，区块 X 为 `floor(方块 X ÷ 16)`，故第 −1 格位于区块 −1。

- `F3+B` 切换实体判定箱。白框显示范围，红色平面表示眼睛高度，蓝线表示适用实体的视线方向。

![F3 + G · 16 × 16 区块边界 · F3 + B · 实体判定箱 · F3 + A · 重新加载区块](./assets/debug-shortcuts.svg)

- `F3+A` 重新加载客户端区块，消除显示空洞，已保存的地形保持不变。`F3+T` 重新加载资源包。

- `F3+H` 切换高级提示框。在物品栏中悬停可查看物品 ID，受损工具还会显示耐久度数值。

- 有权限时按住 `F3`，轻按 `F4` 打开游戏模式切换器，重复按 `F4` 或指向模式，松开 `F3` 应用。`F3+N` 在旁观模式与上一模式间切换。
