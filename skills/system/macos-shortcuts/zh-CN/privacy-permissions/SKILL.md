---
name: macos-shortcuts-privacy-permissions
title: "单条快捷指令的隐私与高级权限"
description: "撤销已记住的授权，并区分 App 级的脚本与数据共享设置。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["还原隐私", "允许运行脚本", "允许共享大量数据"]
sources:
  - title: "调整隐私设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd961a4fc65/7.0/mac/26"
  - title: "高级“快捷指令”设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdfeb05586f/7.0/mac/26"
---

# 单条快捷指令的隐私与高级权限

撤销已记住的授权，并区分 App 级的脚本与数据共享设置。

1. 按 `⌘R` 运行快捷指令。请求访问数据时，对指定内容选择**允许一次**、**始终允许**或**不允许**。

2. 点按快捷指令的信息按钮，再点**隐私**。快捷指令没有数据访问权限时可能不显示该标签页。

3. 取消选择位置或 Safari 浏览器等具体权限。点按**还原隐私**可移除此快捷指令的所有数据访问权限。

![允许一次 — 本次运行 · 隐私 — 还原隐私 · 高级 — 脚本与大量数据](./assets/diagram.svg)

4. 打开`快捷指令 > 设置 > 高级`。**允许运行脚本**适用于整个 App 的脚本操作。macOS 仍可另行询问是否允许控制其他 App。

5. **允许共享大量数据**适用于较大的传输。单条快捷指令的数据访问设置和 macOS 文件权限仍然有效。
