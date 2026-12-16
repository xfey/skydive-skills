---
name: rhino-project-pull
title: "定向投影与沿曲面法线拉回"
description: "通过平行投射或局部最近点将曲线放到目标表面。"
app: rhino
app_name: "Rhino 3D"
app_version: "8"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["Project", "Pull", "工作平面Z", "曲面法线"]
sources:
  - title: "McNeel · Rhino 8 · Project"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/project.htm"
  - title: "McNeel · Rhino 8 · Pull"
    url: "https://docs.mcneel.com/rhino/8/help/zh-cn/commands/pull.htm"
---

# 定向投影与沿曲面法线拉回

两项都位于**曲线 → 从物件建立曲线**。先选曲线或点，再选接收结果的目标物件。

- **投影** `_Project` 使用统一方向。**方向 → 工作平面Z** 沿当前工作平面法线，**视图**沿视线，**自定义**允许另指定方向。

- 投射线可能落空或穿过多个面。结果断开或重叠时从侧面观察投射路径，缩小目标选集。

![定向投影与沿曲面法线拉回 · 投影 · 工作平面 Z / 拉回](./assets/controls.svg)

- **拉回** `_Pull` 沿目标局部法线寻找近点。折叠处最近面会变化，应把原线放在所需一侧附近。

- **松弛**映射编辑点，点间曲线可能离开目标。用作修剪线时关闭此项。
