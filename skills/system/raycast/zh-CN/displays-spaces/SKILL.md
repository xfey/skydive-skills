---
name: raycast-displays-spaces
title: "在显示器和空间之间移动窗口"
description: "分清物理显示器和 macOS 桌面空间，让移动命令作用于正确的窗口。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Window Management", "Move to Next Display", "Move to Next Space", "窗口管理"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
  - title: "Navigation · Raycast Manual"
    url: "https://manual.raycast.com/navigation"
---

# 在显示器和空间之间移动窗口

分清物理显示器和 macOS 桌面空间，让移动命令作用于正确的窗口。

1. 用 **Switch Windows** 激活目标文稿。先退出原生全屏，再移动或调整窗口大小。

2. 用 **Move to Next Display** 或 **Move to Previous Display** 移到另一台显示器，再执行 **Left Half** 贴到目标屏幕左侧。

3. Raycast 以窗口所在显示器计算比例。不同分辨率混用时，先移动再缩放，让新屏幕决定尺寸。

![Move to Next Display → 窗口移到另一块屏幕 · Move to Next Space → 窗口移到另一桌面 · Switch to Next Space → 只切换当前桌面视图](./assets/diagram.svg)

4. 要改变窗口所在的虚拟桌面，对该窗口运行 **Move to Next Space** 或 **Move to Previous Space**。

5. 用 **Switch to Next Space** 或 **Switch to Previous Space** 只切换当前桌面，原窗口仍留在原来的空间。

6. **Minimize on This Display** 会最小化 Raycast 所在屏幕的全部窗口。先查看 **Settings → Launcher → Show Raycast on** 确认启动器显示在哪块屏幕。
