---
name: powertoys-zoomit-mirror
title: "用 ZoomIt 将画面镜像到另一显示器"
description: "将全屏、选区或移动窗口连同指针和批注投到第二块屏幕。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["ZoomIt", "DemoMirror", "跟踪窗口区域"]
sources:
  - title: "ZoomIt · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/zoomit"
---

# 用 ZoomIt 将画面镜像到另一显示器

将全屏、选区或移动窗口连同指针和批注投到第二块屏幕。

1. 连接第二块显示器，启用 **PowerToys 设置 > ZoomIt**。在 **DemoMirror** 中查看快捷键。

2. 按 **Ctrl+9** 镜像全屏与鼠标指针。用 **Ctrl+Shift+9** 拖选区域以限制镜像范围。

3. 将指针放到窗口上，按 **Ctrl+Alt+9** 镜像该窗口。

![屏幕 — Ctrl + 9 → 区域 — Ctrl + Shift + 9 → 窗口 — Ctrl + Alt + 9](./assets/diagram.svg)

4. 窗口会移动或调整大小时保持启用**跟踪窗口区域**，让缩放和笔迹始终对齐内容。

5. 镜像时用 **Ctrl+1** 放大或 **Ctrl+2** 绘制。退出绘制后按 **Ctrl+9** 停止镜像。
