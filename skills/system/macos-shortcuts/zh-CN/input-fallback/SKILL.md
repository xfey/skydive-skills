---
name: macos-shortcuts-input-fallback
title: "快捷指令输入与无输入时的处理"
description: "用同一接收操作兼容所选内容和独立启动。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["快捷指令输入", "停止并回应", "请求输入", "获取剪贴板"]
sources:
  - title: "限制快捷指令的输入 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd8195f96d6/7.0/mac/26"
  - title: "变量类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdd2b316022/7.0/mac/26"
  - title: "输入类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd7644168e1/7.0/mac/26"
---

# 快捷指令输入与无输入时的处理

用同一接收操作兼容所选内容和独立启动。

1. 在**详细信息**中启用**作为快速操作使用**。点按接收操作中的**任何**，再点**清除**，只打开接受的类型。

2. 在**如果没有输入**行点按**继续**。保留此选项时，**快捷指令输入**变量为空，后续操作照常运行。

3. 选**请求输入**并指定图像等类型，仅在没有输入时询问。选**获取剪贴板**可改用当前剪贴板内容。

![继续 — 变量为空 · 请求输入 — 选取类型 · 获取剪贴板 — 当前内容](./assets/diagram.svg)

4. 选**停止并回应**并填写**回应内容**，可在执行首个处理操作前结束运行并说明原因。

5. 按住 Control 键点按后面的文本栏，选`插入变量 > 快捷指令输入`。即使中间操作转换过内容，也可重新引用原始值。
