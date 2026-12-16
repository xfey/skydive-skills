---
name: macos-shortcuts-clipboard
title: "剪贴板输入、仅限本地与到期时间"
description: "读取一次当前剪贴板，并限制新拷贝内容的有效期。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["获取剪贴板", "拷贝至剪贴板", "仅限本地", "到期时间"]
sources:
  - title: "变量类型 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdd2b316022/7.0/mac/26"
  - title: "限制快捷指令的输入 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd8195f96d6/7.0/mac/26"
  - title: "快捷指令完成 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda9578f70f/7.0/mac/26"
---

# 剪贴板输入、仅限本地与到期时间

读取一次当前剪贴板，并限制新拷贝内容的有效期。

1. 搜索**获取剪贴板**，放到需要读取当前内容的位置。复用其输出记号即可保留当时读取的值。

2. 若只在没有输入时使用剪贴板，在接收操作中选`如果没有输入 > 获取剪贴板`。已有选区会优先使用。

3. 添加**拷贝至剪贴板**并选择要拷贝的对象。直接传入图像记号可粘贴图像本身。

![获取剪贴板 — 当前值 → 拷贝至剪贴板 — 仅限本地 → 到期时间 — 日期加 5 分钟](./assets/diagram.svg)

4. 展开卡片，启用**仅限本地**，避免本次内容通过通用剪贴板传到附近设备。

5. 在**到期时间**中插入**调整日期**产生的未来日期，如**当前日期**加五分钟。上一操作输出的是日期，需将拷贝输入重新指定为内容本身。
