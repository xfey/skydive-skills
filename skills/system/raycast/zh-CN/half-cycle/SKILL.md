---
name: raycast-half-cycle
title: "半屏平铺与循环切换宽度"
description: "用 Hyper 快捷键左右分屏，并设置连续按键时的行为。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Window Management", "Left Half", "Right Half", "Hyper Key", "窗口管理"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
  - title: "Hyper Key · Raycast Manual"
    url: "https://manual.raycast.com/hyper-key"
  - title: "Command Aliases & Hotkeys · Raycast Manual"
    url: "https://manual.raycast.com/command-aliases-and-hotkeys"
---

# 半屏平铺与循环切换宽度

用 Hyper 快捷键左右分屏，并设置连续按键时的行为。

1. 先激活可调整大小的窗口，运行 **Left Half** 或 **Right Half**。要上下堆叠则用 **Top Half** 和 **Bottom Half**。

2. 在「系统设置 → 隐私与安全性 → 辅助功能」允许 Raycast 操作窗口。若窗口不响应缩放，先退出原生全屏。

3. 在 **Settings → Window Management** 设置 **Left Half** 与 **Right Half** 的重复操作，可循环切换尺寸，也可移到其他显示器。

![Left Half → 左半屏 · Right Half → 右半屏 · Top Half → 上半屏](./assets/diagram.svg)

4. 要用四个修饰键，在 **Settings → Keyboard → Hyper Key** 选择 **Caps Lock**，启用 **Include Shift** 得到 `⌃⌥⇧⌘`。

5. 依次选中命令，用 `⌘K → Configure Command → Set Hotkey` 录制。例如 `✦H` 向左、`✦L` 向右，也可从 **Presets** 套用熟悉的快捷键方案。

6. 保持窗口焦点，重复按键即可循环。要一步切到固定比例，可直接绑定 **First Third** 或 **Last Two Thirds**。
