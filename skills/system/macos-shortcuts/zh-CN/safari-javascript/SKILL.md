---
name: macos-shortcuts-safari-javascript
title: "在活跃的 Safari 浏览器网页上运行 JavaScript"
description: "通过服务传入活动网页，用 completion() 返回结果。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["在网页上运行 JavaScript", "Safari 浏览器", "completion()"]
sources:
  - title: "“在网页上运行 JavaScript”操作介绍 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd218e2187d/7.0/mac/26"
  - title: "使用“在网页上运行 JavaScript”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdb71a01d93/7.0/mac/26"
  - title: "高级“快捷指令”设置 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdfeb05586f/7.0/mac/26"
---

# 在活跃的 Safari 浏览器网页上运行 JavaScript

通过服务传入活动网页，用 completion() 返回结果。

1. 启用`快捷指令 > 设置 > 高级 > 允许运行脚本`。在编辑器中勾选`详细信息 > 作为快速操作使用 > 服务菜单`。

2. 将输入类型限定为 **Safari 浏览器网页**。搜索**在网页上运行 JavaScript**，指定活跃的 Safari 浏览器标签页或传入的网页。

3. 将示例代码换成 `completion(document.title)`。返回字符串、数字、数组或普通对象，避免直接传回 DOM 节点。

![Safari 浏览器服务 — Safari 浏览器网页 → JavaScript — document.title → completion() — 网页标题](./assets/diagram.svg)

4. 打开网页，选`Safari 浏览器 > 服务 > [快捷指令]` 并回应网页访问提示。URL 字符串本身没有实时文稿对象。

5. 异步操作完成时调用一次 `completion()`。长时间等待或对话框可能导致超时。后续脚本应重新选取原始网页记号作为输入。
