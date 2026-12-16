---
name: raycast-resize-restore
title: "居中、最大化与还原窗口"
description: "决定调整宽度、高度还是两者，并在缩放后恢复原位置。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Window Management", "Center", "Reasonable Size", "Restore", "窗口管理"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
---

# 居中、最大化与还原窗口

决定调整宽度、高度还是两者，并在缩放后恢复原位置。

1. 对焦点窗口执行 **Center**，只把它移到屏幕中央，宽高不变。

2. **Reasonable Size** 按屏幕的 60% 调整，尺寸上限为 1025 × 900 像素。如需居中，再运行 **Center**。

3. 用 **Maximize Height** 拉满高度并保留宽度，用 **Maximize Width** 拉满宽度并保留高度。

![Center → 保持原尺寸 · Maximize Height → 宽度不变 · Maximize → 占满桌面](./assets/diagram.svg)

4. **Maximize** 占满可用桌面。**Toggle Fullscreen** 则进入或退出 App 原生全屏模式。

5. 精确指定尺寸时，运行 **Resize Window** 填写 **Width** 和 **Height**。另用 **Move Window** 输入 `100,100` 等位置坐标。

6. 运行 **Restore** 可还原之前的尺寸和位置。在 **Settings → Window Management** 为它绑定快捷键，便于随时还原。
