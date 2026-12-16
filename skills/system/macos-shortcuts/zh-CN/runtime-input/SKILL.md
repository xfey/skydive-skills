---
name: macos-shortcuts-runtime-input
title: "每次均询问与指定输入类型"
description: "在单个参数处询问，或收集一次回答供多处复用。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["每次均询问", "请求输入", "魔法变量"]
sources:
  - title: "使用“请求输入”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd68b5c9161/7.0/mac/26"
  - title: "使用“每次均询问”变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd8b28e2166/7.0/mac/26"
  - title: "使用变量 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdd02c2780c/7.0/mac/26"
---

# 每次均询问与指定输入类型

在单个参数处询问，或收集一次回答供多处复用。

1. 按住 Control 键点按**重复**次数等参数。选择**每次均询问**，直到执行该操作时再设定。

2. 在文本插入点选`插入变量 > 每次均询问`。放在循环内时，每一轮都可能再次询问。

3. 要复用回答，搜索**请求输入**并填写问题。点按类型，选择文本、数字、日期或时间。

![每次均询问 — 单个设置 · 请求输入 — 数字或日期 · 魔法变量 — 复用回答](./assets/diagram.svg)

4. 展开卡片可预填默认答案。输入文本时，若要用 Return 键结束单行输入，请关闭**允许多行**。

5. 将询问放在循环前，在循环内选择它的魔法变量。数字回答可在**如果**中使用数值比较条件。
