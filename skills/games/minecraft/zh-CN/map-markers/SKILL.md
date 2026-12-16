---
name: minecraft-map-markers
title: "地图比例与旗帜标记"
description: "读取地图覆盖范围并设置带名称的 Java 版标记。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["地图", "旗帜", "导航", "比例尺"]
sources:
  - title: "Minecraft Wiki · 地图"
    url: "https://zh.minecraft.wiki/w/%E5%9C%B0%E5%9B%BE"
  - title: "Minecraft Wiki · 旗帜"
    url: "https://zh.minecraft.wiki/w/%E6%97%97%E5%B8%9C"
---

# 地图比例与旗帜标记

对空地图按使用键初始化。上方为北，主世界中指针显示位置与朝向，超出范围后变为边缘标记。

- 标准地图均为 128×128 像素。等级 `n` 时每像素边长为 `2ⁿ` 格，0 级地图每边覆盖 128 格。

- 每种比例尺的地图中心都对齐固定网格。要绘制相邻区域，需走出当前范围再启用并调整另一张地图至相同比例。

![0 级 · 128 格 · 1 级 · 256 格 · 2 级 · 512 格 · 3 级 · 1,024 格 · 4 级 · 2,048 格](./assets/map-markers.svg)

- Java 版中用铁砧给旗帜命名并放在覆盖范围内。手持地图对旗帜按使用键，生成与旗帜底色相同、带自定义名称的标记。

- 再次用同一地图对旗帜操作可移除标记。共享同一地图编号的副本会同步更新。

- 基岩版没有 Java 版的旗帜标记开关。定位器地图包含玩家标记，不用指南针制作的普通空地图可不显示玩家。
