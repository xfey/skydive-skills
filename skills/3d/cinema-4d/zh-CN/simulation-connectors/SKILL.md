---
name: cinema-4d-simulation-connectors
title: "刚体连接器、弹簧与点约束"
description: "可用关节限制刚体运动、用弹簧恢复静止长度，或连接模拟点。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["铰链", "弹簧", "连接器标签"]
sources:
  - title: "Cinema 4D 2026 · Connector"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNCONSTRAINTOBJECT.html"
  - title: "Cinema 4D 2026 · Connector · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNCONSTRAINTOBJECT-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Spring · Object Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/DYNSPRINGOBJECT-ID_OBJECTPROPERTIES.html"
  - title: "Cinema 4D 2026 · Connector Tag · Tag Properties"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TPBDCONSTRAINT-ID_TAGPROPERTIES.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 刚体连接器、弹簧与点约束

可用关节限制刚体运动、用弹簧恢复静止长度，或连接模拟点。

- 在**模拟 → 连接器**创建连接器并指定两个刚体。把轴心放在连接处。固定锁住相对运动，铰链允许单轴旋转，滑块允许单轴移动。

- 在连接器局部坐标中设置铰链角度限制。相连对象需要重叠时才忽略它们之间的碰撞。启用断裂力或扭矩可在超过负载时释放关节。

![铰链 (角度限制) · 弹簧 (阻尼) · 连接器标签 (搜索半径)](./assets/controls.svg)

- 使用**弹簧**时链接对象 A、B 并选择附着点。静止姿态下设置原长。硬度提高恢复力，阻尼减小振荡。

- 柔性模拟用**连接器标签**建立点约束。限定目标标签，搜索半径略大于间隙后点击创建。查看连线后再改目标长度。
