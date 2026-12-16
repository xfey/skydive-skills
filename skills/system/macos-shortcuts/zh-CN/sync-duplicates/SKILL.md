---
name: macos-shortcuts-sync-duplicates
title: "复制快捷指令与控制 iCloud 同步"
description: "保留可独立编辑的副本，区分会同步到其他设备的资料库更改。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["复制", "重新命名", "iCloud 同步"]
sources:
  - title: "复制快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdf927f44fb/7.0/mac/26"
  - title: "同步快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdb3a4240b0/7.0/mac/26"
  - title: "重新命名快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdd06d1acc9/mac"
---

# 复制快捷指令与控制 iCloud 同步

保留可独立编辑的副本，区分会同步到其他设备的资料库更改。

1. 在资料库中选择卡片，选`编辑 > 复制`（`⌘D`）。副本有独立的操作序列。

2. 选中新卡片并选取`文件 > 重新命名`。为不同版本分别命名，便于“聚焦”和**运行快捷指令**区分。

3. 打开`快捷指令 > 设置 > 通用`，在使用同一 Apple 账户的设备上启用 **iCloud 同步**。

![复制 — ⌘D · 重新命名 — 文件 › 重新命名 · iCloud 同步 — 修改与排列顺序](./assets/diagram.svg)

4. 添加、修改、删除和排列顺序都会同步。删除已同步的原件也会将它从其他设备的资料库中移除。

5. 在目标设备上打开副本查看操作是否可用。**运行 AppleScript** 等 Mac 专用操作同步后仍需在 Mac 上运行。
