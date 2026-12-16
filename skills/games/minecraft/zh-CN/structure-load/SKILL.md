---
name: minecraft-structure-load
title: "结构加载预览与变换"
description: "预览放置范围、调整旋转并控制部分放置。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["结构方块", "结构空位", "命令", "结构完整性"]
sources:
  - title: "Minecraft Wiki · 结构方块"
    url: "https://zh.minecraft.wiki/w/%E7%BB%93%E6%9E%84%E6%96%B9%E5%9D%97"
  - title: "Minecraft Wiki · 结构空位"
    url: "https://zh.minecraft.wiki/w/%E7%BB%93%E6%9E%84%E7%A9%BA%E4%BD%8D"
---

# 结构加载预览与变换

创造模式下以管理员身份打开结构方块，切换到**加载模式**。输入已保存的完整命名空间与路径，例如 `demo:room`。

- 设置从当前加载方块到放置原点的**相对位置**。启用**显示边框**查看预期范围。

- 按**加载**。若保存尺寸与方块缓存的尺寸不同，Java 版先准备边框。尺寸已一致时可能立即放置。

![加载 ID · demo:room · 变换 · 镜像与旋转 · 结构完整性 · 1.0 = 完整](./assets/structure-load.svg)

- 重新打开后可设置镜像及每次 90° 的旋转。变换围绕放置原点进行，边框可能伸向负轴方向。

- **结构完整性**为 1 时放置全部适用方块。降低数值会随机略过部分方块。固定非零种子可复现部分放置结果。

- 按需设置**包括实体**，在尺寸已就绪时点击**加载**放置。重复加载可能复制已保存的实体并覆盖已有方块。
