---
name: raycast-window-fractions
title: "选择三分栏、四分栏、四角与六宫格"
description: "通过命令名称区分全高竖栏与上下两行的网格区域。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Window Management", "Thirds", "Quarters", "Sixths", "窗口管理"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
---

# 选择三分栏、四分栏、四角与六宫格

通过命令名称区分全高竖栏与上下两行的网格区域。

1. 在 **Root Search** 运行 **First Third**、**Center Third** 或 **Last Third**，让当前窗口占据全高的左、中、右一栏。

2. 分别激活两个窗口，依次执行 **First Two Thirds** 和 **Last Third**。左右对调则用 **First Third** 和 **Last Two Thirds**。

3. 四条窄竖栏从左到右依次为 **First Fourth**、**Second Fourth**、**Third Fourth**、**Last Fourth**。

![First Fourth → 全高四分之一栏 · Top Left Quarter → 左上角四分之一区域 · Bottom Center Sixth → 下排中间一格](./assets/diagram.svg)

4. **Quarter** 占一半宽度和一半高度。例如 **Top Left Quarter** 在左上角，**Bottom Right Quarter** 在右下角。

5. 在三列两行的网格中，**Top Center Sixth** 和 **Bottom Center Sixth** 分别位于中上和中下。把 Center 换成 Left 或 Right 可选两侧。

6. 在 **Settings → Window Management** 调整窗口间距 **Window Gap** 和屏幕边距 **Screen Gap**。App 自身的最小宽度可能限制窄栏尺寸。
