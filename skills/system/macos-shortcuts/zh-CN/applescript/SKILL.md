---
name: macos-shortcuts-applescript
title: "运行 AppleScript 并传入列表、返回记录"
description: "读取操作输入列表，将 AppleScript 记录作为词典输出。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["运行 AppleScript", "记录", "词典", "自动化"]
sources:
  - title: "高级“快捷指令”设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdfeb05586f/7.0/mac/26"
  - title: "“快捷指令”的新功能 · Apple 支持"
    url: "https://support.apple.com/zh-cn/101583"
  - title: "词典 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd43b69f337/7.0/mac/26"
---

# 运行 AppleScript 并传入列表、返回记录

读取操作输入列表，将 AppleScript 记录作为词典输出。

1. 启用`快捷指令 > 设置 > 高级 > 允许运行脚本`。搜索**运行 AppleScript**，放在生成列表的操作之后。

2. 保留模板的 `on run {input, parameters}` 和 `end run` 两行。将操作的输入记号指定为要处理的列表。

3. 在处理程序内用 `count of input` 获取长度。取 `item 1 of input` 之前先判断数量大于零。

![输入 — A, B, C → AppleScript — count of input → 词典 — {total: 3}](./assets/diagram.svg)

4. 将返回行改为 `return {total:(count of input)}`。记录会变成词典。添加**获取词典值**并填写 `total`。

5. `tell application` 块可能触发单独的 macOS 提示。可在`系统设置 > 隐私与安全性 > 自动化`中查看针对各 App 的控制权限。
