---
name: macos-shortcuts-url-schemes
title: "快捷指令 URL 方案与 x-callback-url"
description: "打开编辑器、带输入运行指定快捷指令，或将文本返回调用 App。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["打开 URL", "run-shortcut", "x-callback-url"]
sources:
  - title: "打开、创建和运行快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda283236d7/7.0/mac/26"
  - title: "通过 URL 运行快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd624386f42/7.0/mac/26"
  - title: "使用 x-callback-url · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdcd7f20a6f/7.0/mac/26"
---

# 快捷指令 URL 方案与 x-callback-url

打开编辑器、带输入运行指定快捷指令，或将文本返回调用 App。

1. 用 **URL** 构造链接并交给**打开 URL**。`shortcuts://create-shortcut` 打开空白编辑器，`shortcuts://open-shortcut?name=My%20Tool` 按名称打开编辑器。

2. 从其他 App 调用可用 `shortcuts://run-shortcut?name=My%20Tool&input=text&text=A%26B`。收到的**快捷指令输入**是 `A&B`。

3. 改用 `input=clipboard` 可读取剪贴板。此时会忽略 `text` 参数。

![open-shortcut — 打开编辑器 · run-shortcut — input=text · x-success — result=…](./assets/diagram.svg)

4. 需要回调时改用 `shortcuts://x-callback-url/run-shortcut`，保留查询并追加已编码的 `x-success` URL。文本输出会传入 `result`。

5. 用 `x-cancel` 处理取消，`x-error` 接收带 `errorMessage` 的错误。在两个快捷指令之间传递结构化数据可用**运行快捷指令**。
