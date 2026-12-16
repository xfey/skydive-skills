---
name: macos-shortcuts-split-combine
title: "拆分文本与合并文本的分隔符"
description: "将字符串拆成列表，再用不同分隔符连接。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["文本", "拆分文本", "合并文本"]
sources:
  - title: "转换操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd1d9413cfb/7.0/mac/26"
  - title: "使用列表操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd4dcacc115/7.0/mac/26"
---

# 拆分文本与合并文本的分隔符

将字符串拆成列表，再用不同分隔符连接。

1. 添加**拆分文本**，点按分隔符，选**新行**、**空格**或**每个字符**，指定每一项的边界。

2. 选**自定义**时输入实际分隔符。若只用逗号拆分 `A, B`，第二项开头仍有空格。

3. 用**从列表中获取项目**取单个字段，或先用**重复每一项**逐项处理，再合并结果。

![文本 — A,B,C → 拆分文本 — A   •   B   •   C → 合并文本 — A / B / C](./assets/diagram.svg)

4. 添加**合并文本**并指定列表，设置新的分隔符。自定义 ` / ` 会在相邻值之间插入两侧带空格的斜杠。

5. 按字面拆分也会切开引号内的逗号。边界有规律时，可用**匹配文本**提取要保留的字段。
