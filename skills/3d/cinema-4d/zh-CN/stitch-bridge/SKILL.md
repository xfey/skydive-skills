---
name: cinema-4d-stitch-bridge
title: "缝合与桥接的点对匹配"
description: "边界可按点对焊接，也可保留两排点并生成连接面。"
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: zh-CN
os: [macos, windows]
tags: ["缝合", "桥接", "配对边界", "焊至中点", "桥接面带"]
sources:
  - title: "Cinema 4D 2026 · Stitch and Sew"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLSTITCHANDSEW.html"
  - title: "Cinema 4D 2026 · Bridge"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/TOOLBRIDGE.html"
  - title: "Cinema 4D 2026 · Keyboard Shortcuts"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/Shortcuts.html"
  - title: "Maxon Cinema 4D 2026.4 简体中文界面资源"
    url: "https://www.maxon.net/zh/downloads/cinema-4d-2026-downloads"
---

# 缝合与桥接的点对匹配

边界可按点对焊接，也可保留两排点并生成连接面。

- 在同一可编辑对象上选两排点数相同的开放边界。按 **M~P** 缝合，从一侧的点或边拖到另一侧对应位置。

- 直接拖动会把第一排焊到第二排。反向拖动可交换固定侧。**⌘+拖动**（Windows **Ctrl+拖动**）焊到两排中点。

![配对边界 (M~P) · 焊至中点 (⌘ · Ctrl) · 桥接面带 (⇧ + 拖动)](./assets/controls.svg)

- **⇧+拖动**保留两侧边界，在中间补面。封闭循环需从对应顶点开始，避免面带错位扭转。

- 需要逐段控制时按 **B** 或 **M~B** 桥接。在两条边界边间拖动生成四边面，可先分割不规则开口再补面。
