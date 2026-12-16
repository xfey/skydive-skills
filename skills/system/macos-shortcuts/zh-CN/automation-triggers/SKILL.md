---
name: macos-shortcuts-automation-triggers
title: "macOS Tahoe 的时间、App 与设备触发器"
description: "将事件关联到现有快捷指令，并选择何时需要确认。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["自动化", "特定时间", "App", "立即运行"]
sources:
  - title: "macOS Tahoe 26 makes the Mac more capable, productive, and intelligent than ever · Apple Newsroom（英文）"
    url: "https://www.apple.com/newsroom/2025/06/macos-tahoe-26-makes-the-mac-more-capable-productive-and-intelligent-than-ever/"
  - title: "Add automations · Apple 支持（英文）"
    url: "https://support.apple.com/guide/shortcuts-mac/add-automations-apdfbdbd7123/mac"
  - title: "Intro to automation shortcuts · Apple 支持（英文）"
    url: "https://support.apple.com/guide/shortcuts-mac/intro-to-automation-shortcuts-apd690170742/mac"
---

# macOS Tahoe 的时间、App 与设备触发器

将事件关联到现有快捷指令，并选择何时需要确认。

1. 在 macOS Tahoe 边栏中打开**自动化**，点按 **+** 新建自动化。还可用连接显示器或向文件夹添加文件的事件触发。

2. 选择**特定时间**时指定时间和重复周期。选择 **App** 时指定应用以及在打开还是关闭时触发。

3. 选**确认后运行**可先收到通知。支持时也可选**立即运行**。需要交互的操作仍可能暂停执行。

![特定时间 — 时间与周期 → App — 打开或关闭 → 立即运行 — 跳过触发确认](./assets/diagram.svg)

4. 选择已有快捷指令，或在自动化编辑器添加**运行快捷指令**并指定目标。可复用的步骤放在目标快捷指令中。

5. 重新打开自动化可修改触发事件或停用。即使快捷指令通过 iCloud 同步，也要分别查看每台 Mac 上的启用状态。
