---
name: raycast-quit-apps
title: "隐藏应用、批量退出与结束单个进程"
description: "保留指定 App 的运行状态，分清正常退出和强制结束。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["System Actions", "Quit All Apps", "Kill Process", "Force Quit Application", "系统与扩展"]
sources:
  - title: "System Commands · Raycast Manual"
    url: "https://manual.raycast.com/system-commands"
  - title: "Applications · Raycast Manual"
    url: "https://manual.raycast.com/applications"
  - title: "Kill Process · Raycast Store"
    url: "https://www.raycast.com/rolandleth/kill-process"
  - title: "System · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/system"
---

# 隐藏应用、批量退出与结束单个进程

保留指定 App 的运行状态，分清正常退出和强制结束。

1. 运行 **Hide All Apps Except Frontmost** 可隐藏其他窗口，背后的 App 会继续运行。

2. 要退出所有 App，v2 用 **Quit All Apps**，v1 用 **Quit All Applications**。**Quit All Apps Except Frontmost** 会保留前台 App。

3. 按 `⌘,` 在设置中搜 **Quit All Apps**，到 **Excluded Applications** 添加例外。**Show Warning Before Quitting Applications** 同时控制两条批量退出命令的确认提示。

![Hide → 应用继续运行 · Quit All Apps → 保留例外应用 · Kill Process → 商店扩展，针对单个进程](./assets/diagram.svg)

4. 只处理一个 App 时，在主搜索中选中它，按 `⌃⇧Q` 执行 **Quit Application**，或按 `⌘R` 执行 **Restart Application**。
5. App 无响应时才考虑 **Force Quit Application**（`⌃⌥⇧Q`），强制退出可能丢失未保存的更改。

6. 若要单独处理后台进程，在 **Store** 安装 `rolandleth` 的 **Kill Process**。运行后按进程名筛选，核对 CPU 或内存占用，按 `⌘K` 查看所选进程的结束选项。
