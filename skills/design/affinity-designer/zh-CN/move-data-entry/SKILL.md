---
name: affinity-designer-move-data-entry
title: "移动数据输入与环形复制"
description: "在同一预览中指定副本数量、中心间距、旋转角度和累积缩放。"
app: affinity-designer
app_name: "Affinity Designer 2"
app_version: "2.5–2.6"
category: design
lang: zh-CN
os: [macos, windows]
tags: ["距离", "旋转", "比例", "移动/复制"]
sources:
  - title: "Affinity Designer 2 · 复制对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/duplicate.html"
  - title: "Affinity Designer 2 · 变换对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/transform.html"
  - title: "Affinity Designer 2 · 旋转和切变对象"
    url: "https://affinity.help/designer2/zh-Hans.lproj/pages/ObjectControl/rotateShear.html"
---

# 移动数据输入与环形复制

在同一预览中指定副本数量、中心间距、旋转角度和累积缩放。

1. 用**移动工具 (V)** 选中图稿，按 **Return**（**Enter**）打开**移动/复制**。勾选**复制**并设置**副本数量**，原件另计。

2. **距离**按中心到中心测量。**角度**指定移动方向，**旋转**指定每个副本的转角。创建网格时先横向复制，再选中整行沿纵向重复。

![移动数据输入与环形复制 · 距离 · 旋转 · 比例](./assets/controls.svg)

3. 要均分为 **n** 个位置，启用变换原点并将其拖到圆心，位移归零，设**旋转 = 360° / n**，副本数为 **n − 1**。八等分即旋转 45°、复制七份。

4. **比例**逐份累积。**插入模式**决定新项目放在前方还是后方。预览时仍可移动枢轴，单击**重置**清除预览，单击**确定**应用。
