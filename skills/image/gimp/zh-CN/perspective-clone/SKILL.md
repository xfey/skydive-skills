---
name: gimp-perspective-clone
title: "透视克隆的平面对位"
description: "先定义纵深平面，再按透视变化复制纹理。"
app: gimp
app_name: "GIMP"
app_version: "3.0"
category: image
lang: zh-CN
os: [macos, windows, linux]
tags: ["透视克隆", "平面走向", "采样点", "投影尺度", "绘画文字"]
sources:
  - title: "GIMP 3.0 — 透视克隆"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-perspective-clone.html"
  - title: "GIMP 3.0 — 克隆"
    url: "https://docs.gimp.org/3.0/zh_CN/gimp-tool-clone.html"
---

# 透视克隆的平面对位

透视网格定义单个平面，来源和目标应共享灭点方向。

`工具 > 绘画工具 > 透视克隆`

1. 选透视调整模式，拖动网格四角，使两组线都跟随表面。
2. 切到克隆模式。选取来源时保持网格就位。
3. 按 **Cmd**（Windows/Linux 为 **Ctrl**）在平面上点选来源。沿同一表面绘画，投射对应纹理。

![平面走向 · 采样点 · 投影尺度](./assets/diagram.svg)

4. 相邻笔触采用对齐取样。扩大修复范围前比较近端和远端间距。
5. 转到朝向不同的平面时重新调整透视，改网格后重设来源。
