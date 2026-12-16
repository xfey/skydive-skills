---
name: illustrator-radial-repeat
title: "用径向重复构造十二瓣花标"
description: "用实例数确定分度，再用半径和拆分手柄控制花瓣交叠与开口。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [径向重复, 花标, 实例数, 对称]
sources:
  - title: "创建径向重复"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-patterns/create-radial-repeats.html"
  - title: "设置径向重复选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-patterns/set-radial-repeat-options.html"
---

# 用径向重复构造十二瓣花标

只画一瓣就能控制整圈。调重复半径可改变中孔大小，花瓣原形保持不变。

1. 将尖瓣和叶脉按 **Cmd+G**（Windows **Ctrl+G**）编组，尖端朝上，选 `对象 > 重复 > 径向`。
2. 选中重复对象，打开 `对象 > 重复 > 选项`。设**实例数 12、半径 60 px**，每瓣间隔 **360° ÷ 12 = 30°**。

![从一瓣生成整圈，花瓣与叶脉编组，12 个实例，每隔 30° 一瓣](./assets/setup.svg)

3. 把圆形半径手柄往内拖，让相邻花瓣根部稍微交叠。拖定界框角点会连花瓣一起缩放。
4. 双击一瓣，用**直接选择工具（A）**拉宽一侧肩部，十二瓣一起变化。按 **Esc** 退出隔离模式。
5. 要做开口花环，拖圆周上的拆分手柄隐藏一段。直接改实例数会重新分配整圈花瓣。

![调整花心与开口，减小半径，收紧花心，拖动拆分手柄留出缺口](./assets/result.svg)
