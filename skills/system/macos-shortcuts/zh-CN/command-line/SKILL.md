---
name: macos-shortcuts-command-line
title: "从终端调用快捷指令并指定输入输出类型"
description: "列出、查看和运行快捷指令，保留文件输入并指定输出格式。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["shortcuts run", "shortcuts view", "输入路径", "输出类型"]
sources:
  - title: "从命令行运行快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd455c82f02/7.0/mac/26"
  - title: "快捷指令完成 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda9578f70f/7.0/mac/26"
---

# 从终端调用快捷指令并指定输入输出类型

列出、查看和运行快捷指令，保留文件输入并指定输出格式。

1. 在“终端”中运行 `shortcuts list` 或 `shortcuts list --folders`。`shortcuts list -f "Folder"` 只适用于自定义文件夹。

2. 运行 `shortcuts view "Convert"` 在编辑器中查看同名快捷指令。末尾操作没有输出时，用**停止并输出**指定结果。

3. 将名称换为实际名称后运行 `shortcuts run "Convert" -i input.png -o output.jpg`。在 `-i` 后指定多个路径可传入列表。

![输入路径 — -i input.png → shortcuts run — 快捷指令输入 → 输出路径 — -o output.jpg](./assets/diagram.svg)

4. 经管道传入的路径字符串会被当作文本。要通过管道输出，可省略 `-o`，用 `--output-type public.jpeg` 请求 JPEG 数据。

5. 出现对话框时，命令会暂停等待回应。结束后立即用 `echo $?` 查看退出状态，0 代表成功，1 代表失败。
