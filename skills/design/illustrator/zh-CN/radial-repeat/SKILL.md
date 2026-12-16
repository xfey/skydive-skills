---
name: illustrator-radial-repeat
title: "径向重复：实例数、半径与开口控制"
description: "径向重复围绕中心分布关联实例，可分别调整重叠顺序、角间距和开口。"
app: illustrator
app_name: "Adobe Illustrator"
app_version: "2025+"
category: design
lang: zh-CN
os: [macos, windows]
tags: [径向重复, 半径, 实例数, 拆分器]
sources:
  - title: "创建径向重复"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-patterns/create-radial-repeats.html"
  - title: "设置径向重复选项"
    url: "https://helpx.adobe.com/cn/illustrator/desktop/paint-and-fill/create-and-edit-patterns/set-radial-repeat-options.html"
---

# 径向重复：实例数、半径与开口控制

所有实例共用一份原稿。实例数决定角间距，半径决定实例到中心的距离。

1. **创建**　多部件原稿可先按 **Cmd+G**（Windows **Ctrl+G**）编组。选中原稿，执行 `对象 > 重复 > 径向`。
2. **设置角间距**　拖动实例手柄，或在 `对象 > 重复 > 选项` 中设置**实例数**。整圈 N 个实例的角间距为 **360° ÷ N**。12 个实例时每隔 30° 排列一个。

![径向重复的角间距 · 一个原始对象 · 12 个实例，角间距为 30°](./assets/setup.svg)

3. **设置半径**　向内拖圆形半径手柄可缩小间距，也可在选项中输入**半径**。拖定界框角点会连同原稿形状一起缩放整个重复对象。
4. **调整开口**　拖动圆周上的拆分器可移除部分实例，其余实例的角间距不变。勾选**反向重叠**可调换相邻实例交叠时的前后顺序。
5. **编辑或扩展**　双击实例，用**直接选择工具**（**A**）修改原稿，所有实例同步更新。按 **Esc** 退出。`对象 > 扩展` 将重复对象转为普通编组图稿。

![半径与拆分手柄 · 减小半径，实例大小不变 · 拖动拆分器留出开口](./assets/result.svg)
