---
name: macos-shortcuts-jxa
title: "运行用于 Mac 自动化的 JavaScript（JXA）"
description: "用 run 处理程序转换列表，或查询支持脚本的 Mac App。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["用于 Mac 自动化的 JavaScript", "JXA", "自动化"]
sources:
  - title: "高级“快捷指令”设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdfeb05586f/7.0/mac/26"
  - title: "浏览操作列表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc33e4f4da/7.0/mac/26"
  - title: "词典 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd43b69f337/7.0/mac/26"
---

# 运行用于 Mac 自动化的 JavaScript（JXA）

用 run 处理程序转换列表，或查询支持脚本的 Mac App。

1. 启用`快捷指令 > 设置 > 高级 > 允许运行脚本`。在操作库输入 `JavaScript`，选取用于 Mac 自动化的 JavaScript 操作。

2. 在操作顶部选择输入记号。保留 `function run(input, parameters)`，将代码放在大括号内。

3. 对传入的列表使用 `return input.length` 返回长度。列表非空时，JavaScript 用 `input[0]` 读取首项。

![输入 — A, B → run(input, parameters) — input.length → 返回值 — 2](./assets/diagram.svg)

4. 查询“访达”时可用 `return Application("Finder").name()`。macOS 可能在`隐私与安全性 > 自动化`中请求控制“访达”的权限。

5. 用**快速查看**检查返回值。JXA 在 Safari 浏览器网页环境之外运行。使用 `document` 和 `completion()` 时请选择**在网页上运行 JavaScript**。
