---
name: macos-shortcuts-sign-shortcut
title: "在终端中为导出的 .shortcut 文件签名"
description: "选择签名模式，生成可供导入的独立签名文件。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["文件 > 导出", "shortcuts sign", ".shortcut"]
sources:
  - title: "从命令行运行快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd455c82f02/7.0/mac/26"
  - title: "共享快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdf01f8c054/7.0/mac/26"
  - title: "导入快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd02bffbaac/7.0/mac/26"
---

# 在终端中为导出的 .shortcut 文件签名

选择签名模式，生成可供导入的独立签名文件。

1. 在资料库中选中快捷指令，选`文件 > 导出`得到 `.shortcut` 文件。签名命令的输入是文件路径。

2. 在“终端”中进入导出文件夹，将名称换成实际文件名，运行 `shortcuts sign --mode anyone --input "A.shortcut" --output "B.shortcut"`。

3. `anyone` 模式允许任何人导入。Apple 会收到副本进行验证。另设输出路径可保留原文件。

![文件 › 导出 — A.shortcut → shortcuts sign — --mode anyone → 输出 — B.shortcut](./assets/diagram.svg)

4. 若接收者的通讯录中有你，可改用 `--mode people-who-know-me`。此模式会包含签名者的联系信息。

5. 在“访达”中连按输出文件，打开导入预览。修改来源工作流程后，重新导出修订版再签名。
