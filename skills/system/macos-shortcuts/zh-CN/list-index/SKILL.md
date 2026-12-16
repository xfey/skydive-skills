---
name: macos-shortcuts-list-index
title: "列表构建、从 1 开始的索引与范围"
description: "保留不同类型的对象，自动取出单项或包含两端的区间。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["列表", "从列表中获取项目", "索引", "范围"]
sources:
  - title: "使用列表操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd4dcacc115/7.0/mac/26"
  - title: "使用“重复”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc11deb2c1/7.0/mac/26"
---

# 列表构建、从 1 开始的索引与范围

保留不同类型的对象，自动取出单项或包含两端的区间。

1. 从操作库添加**列表**。每项占一行，将文件或图像变量单独放在一行可保留类型。

2. 记号旁的文字会使整行转成文本。在列表后放置**快速查看**，即可按顺序逐项浏览对象。

3. 添加**从列表中获取项目**。点按**第一项**，可改选**最后一项**或**随机项**，无需输入索引。

![列表 — A   B   C   D · 索引 — 2 → B · 范围 — 2 … 4 → B C D](./assets/diagram.svg)

4. 按索引获取时，索引 1 代表第一行。循环的**重复索引**也从 1 开始。

5. 选按范围获取并填写两个端点。第 2 到第 4 项共返回三项。可用**计数**限制动态结束索引。
