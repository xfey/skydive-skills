---
name: powertoys-window-hopper
title: "用 Window Hopper 切换同一应用的窗口"
description: "在前台应用内部预览窗口、反向选择或取消切换。"
app: powertoys
app_name: "Microsoft PowerToys"
app_version: "PowerToys 0.102"
category: system
lang: zh-CN
os: [windows]
tags: ["窗口切换器", "同一应用", "窗口预览"]
sources:
  - title: "窗口切换器 · Microsoft Learn"
    url: "https://learn.microsoft.com/zh-cn/windows/powertoys/window-hopper"
---

# 用 Window Hopper 切换同一应用的窗口

在前台应用内部预览窗口、反向选择或取消切换。

1. 启用 **PowerToys 设置 > 窗口切换器（Window Hopper）**。前台应用至少有两个符合条件的窗口才会显示切换器。

2. 按住 **Alt** 并轻按重音符键，通常位于 **Tab** 上方。保持按住 **Alt** 查看预览。

3. 反复按 `` Alt+` `` 前进。加入 **Shift**，用 `` Alt+Shift+` `` 在同一列表中后退。

![范围 — 前台应用 → 反向 — 加按 Shift → 激活 — 松开 Alt](./assets/diagram.svg)

4. 松开 **Alt** 激活高亮窗口。松开 **Alt** 前按 **Esc** 可保留原窗口焦点。

5. 键盘键位不同时可分别修改**下一个窗口**和**上一个窗口**。跨应用切换仍用 **Alt+Tab**。
