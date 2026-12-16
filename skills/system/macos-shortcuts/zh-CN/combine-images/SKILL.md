---
name: macos-shortcuts-combine-images
title: "拼接图像的方向、网格与间距"
description: "在同一画布排列有序图像列表并推算输出尺寸。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["拼接图像", "合并图像", "网格", "间距"]
sources:
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "使用列表操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd4dcacc115/7.0/mac/26"
  - title: "从命令行运行快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd455c82f02/7.0/mac/26"
---

# 拼接图像的方向、网格与间距

在同一画布排列有序图像列表并推算输出尺寸。

1. 搜索**拼接图像**（指南也称“合并图像”）并指定整个列表。要控制顺序，可将各图像记号分别放到**列表**的每一行。

2. 选**水平**排成一行，或选**垂直**排成一列。可用**调整图像大小**统一同一行的高度或同一列的宽度。

3. 选**网格**平铺图像。先裁剪为相同宽高比，可使各格形状保持一致。

![水平 — A   B   C · 垂直 — 3 行 · 网格 — 4 张排成 2 × 2](./assets/diagram.svg)

4. 展开卡片，以像素设定**间距**。三张宽 400 像素的图横排，间距为 10 像素时总宽为 1220 像素。

5. 循环调整尺寸后，将**重复结果**交给一个拼接操作。在循环内部拼接时，每轮默认只有当前项目。
