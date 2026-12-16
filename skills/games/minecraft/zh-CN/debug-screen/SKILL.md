---
name: minecraft-debug-screen
title: "F3 坐标、生物群系与亮度"
description: "读取玩家脚下的位置、朝向与亮度。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["调试屏幕", "坐标", "亮度", "F3"]
sources:
  - title: "Minecraft Wiki · 调试屏幕"
    url: "https://zh.minecraft.wiki/w/%E8%B0%83%E8%AF%95%E5%B1%8F%E5%B9%95"
  - title: "Minecraft Wiki · 坐标"
    url: "https://zh.minecraft.wiki/w/%E5%9D%90%E6%A0%87"
  - title: "Minecraft Wiki · 亮度"
    url: "https://zh.minecraft.wiki/w/%E4%BA%AE%E5%BA%A6"
---

# F3 坐标、生物群系与亮度

Java 版 1.21.8 按 `F3`，Mac 功能键控制媒体时加按 `Fn`。**XYZ** 是脚部精确位置，**Block** 是脚部所在方块。

- 方块坐标各轴均向下取整，X = −0.2 属于第 −1 格。右侧 **Targeted Block** 是准星指向的方块。

- **Facing** 显示朝向和旋转角。向东 X 增大，向南 Z 增大，向上 Y 增大。低头时俯仰角增大。

![向东 X 增大，向南 Z 增大，向上 Y 增大](./assets/debug-screen.svg)

- **Biome** 显示当前位置的生物群系。Java 版生物群系可随高度变化，洞穴和正上方地表可能显示不同 ID。

- **Client Light** 分列天空光和方块光，范围为 0–15。方块光为零时仍可能有天空光，不同生物的生成条件也有差异。

- 简化调试信息可能隐藏部分字段。Java 版 1.21.9 起可用 `F3+F6` 配置条目。基岩版可在世界设置开启**显示坐标**。
