---
name: macos-shortcuts-url-encoding
title: "URL 编码、展开 URL 与打开 URL"
description: "转义单个查询值，解析重定向并交给对应 App 打开。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["URL 编码", "展开 URL", "打开 URL"]
sources:
  - title: "通过 URL 运行快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd624386f42/7.0/mac/26"
  - title: "使用其他 App 的 URL 方案 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd68802640c/7.0/mac/26"
  - title: "提出第一个 API 请求 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd58d46713f/7.0/mac/26"
---

# URL 编码、展开 URL 与打开 URL

转义单个查询值，解析重定向并交给对应 App 打开。

1. 搜索 **URL 编码**并选择编码操作。单独传入参数值，使 `A&B` 变成 `A%26B`。

2. 在 **URL** 的参数名后插入编码结果。用作参数分隔符的 `?`、`=` 和 `&` 保持原样。

3. 读取经过百分号编码的组成部分时将操作切换为解码。重复编码会让 `%26` 变成 `%2526`。

![文本 — A&B → URL 编码 — A%26B → URL — ?q=A%26B](./assets/diagram.svg)

4. 处理短链接时添加**展开 URL**。该操作会访问目标以解析重定向，返回解析后的 URL。

5. 将记号传给**打开 URL** 以交给已注册的 App。若后续操作需要响应体，使用**获取 URL 内容**。
