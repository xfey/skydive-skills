---
name: macos-shortcuts-shell-input
title: "运行 Shell 脚本的标准输入与参数"
description: "选取 Shell，保留各参数边界并获取标准输出。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["运行 Shell 脚本", "标准输入", "作为参数", "以管理员身份运行"]
sources:
  - title: "高级“快捷指令”设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdfeb05586f/7.0/mac/26"
  - title: "使用变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdd02c2780c/7.0/mac/26"
  - title: "浏览操作列表 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc33e4f4da/7.0/mac/26"
---

# 运行 Shell 脚本的标准输入与参数

选取 Shell，保留各参数边界并获取标准输出。

1. 打开`快捷指令 > 设置 > 高级 > 允许运行脚本`。搜索**运行 Shell 脚本**并展开操作。

2. 在 **Shell** 中选取 `/bin/zsh` 等解释器，将**输入**绑定到变量。默认搜索路径以外的工具应使用绝对路径。

3. 将**传递输入**设为传给标准输入（stdin）以处理文本流。`cat` 原样输出文本流，`wc -l` 统计换行符。

![Shell — /bin/zsh · 传给标准输入 — cat · 作为参数 — "$1"   "$@"](./assets/diagram.svg)

4. 选**作为参数**传入独立项目。在 zsh 中，`"$1"` 取首项，`printf '%s\n' "$@"` 将各参数分行输出并保留空格。

5. 下一操作接收标准输出。**以管理员身份运行**会为脚本请求提升权限。处理用户文件和文本时可保持关闭。
