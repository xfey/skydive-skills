---
name: macos-shortcuts-run-shortcut
title: "运行快捷指令并传递结构化输入输出"
description: "将命名参数传入子快捷指令，并向调用方返回词典。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["词典", "运行快捷指令", "停止并输出"]
sources:
  - title: "使用“重复”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc11deb2c1/7.0/mac/26"
  - title: "快捷指令完成 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda9578f70f/7.0/mac/26"
  - title: "词典 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd43b69f337/7.0/mac/26"
---

# 运行快捷指令并传递结构化输入输出

将命名参数传入子快捷指令，并向调用方返回词典。

1. 在调用方添加**词典**，用键命名各参数。为每个值选择数字或文本等所需类型。

2. 添加**运行快捷指令**，点按名称选取子快捷指令。展开卡片，将**输入**设为词典记号。

3. 在子快捷指令中将**获取词典值**指向**快捷指令输入**。每个键都从同一记号读取，避免误用上次查询结果。

![词典 — {value, unit} → 运行快捷指令 — 快捷指令输入 → 停止并输出 — {result, unit}](./assets/diagram.svg)

4. 构建返回词典并在**停止并输出**中选择它。两个快捷指令中的局部变量名称互相独立。

5. 回到调用方，将**运行快捷指令**的结果用作下一次查询的词典。快捷指令调用自身时会再次开始执行。
