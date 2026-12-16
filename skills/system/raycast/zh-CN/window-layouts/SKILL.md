---
name: raycast-window-layouts
title: "按显示器组合保存多 App 布局"
description: "捕获可见窗口，或在 Pro 布局中指定各 App 的屏幕、位置和启动参数。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Create Layout", "Save Current Layout", "Other Windows", "Pro", "窗口管理"]
sources:
  - title: "Window Management · Raycast Manual"
    url: "https://manual.raycast.com/window-management"
  - title: "Cloud Sync · Raycast Manual"
    url: "https://manual.raycast.com/cloud-sync"
---

# 按显示器组合保存多 App 布局

捕获可见窗口，或在 Pro 布局中指定各 App 的屏幕、位置和启动参数。

1. 先排好窗口，运行 **Save Current Layout** 生成布局草稿。要从空白开始，在 **Window Management** 用 **Create Layout**。

2. 在右侧 **Windows** 面板为每个 App 指定显示器、尺寸、位置和偏移。每台显示器最多安排八个窗口。

3. 用 **+ → Add Visible Windows** 补入可见窗口。**Argument** 可选 **Quicklink**、**File or Folder**、**URL** 或 **Command Line Arguments**。

![Laptop → 内屏双窗口 · Display 1 → 主屏工作区 · Display 2 → 副屏上下排列](./assets/diagram.svg)

4. 在 **Other Windows** 选 **None** 保留未列入的窗口。**Minimize Others** 收到程序坞，**Close Others** 请求关闭，可能提示保存。

5. 分别保存适配笔记本内屏和外接屏的布局并取不同名称。按当前屏幕组合在主搜索调用，或在 **Settings → Shortcuts** 分别绑定快捷键。

6. 若开启台前调度后只能看到最上层窗口，先按住 `⇧` 把 App 编到同一组，再应用布局。
