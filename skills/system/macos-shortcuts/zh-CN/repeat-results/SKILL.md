---
name: macos-shortcuts-repeat-results
title: "重复次数、重复项目与重复结果"
description: "分别引用当前项目及其序号，汇集每轮的输出。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["重复", "重复每一项", "重复项目", "重复索引", "重复结果"]
sources:
  - title: "使用“重复”操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdc11deb2c1/7.0/mac/26"
  - title: "使用列表操作 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd4dcacc115/7.0/mac/26"
---

# 重复次数、重复项目与重复结果

分别引用当前项目及其序号，汇集每轮的输出。

1. 添加**重复**来指定固定次数。按住 Control 键点按次数，选数字变量或**每次均询问**来动态设定次数。

2. 处理列表时用**重复每一项**并选取列表记号。将循环操作拖到**结束重复**之前的缩进区域。

3. 在循环内，**重复项目**表示当前对象。两种循环中的**重复索引**都从 1 开始。

![重复每一项 — A    B    C → 重复索引 — 1    2    3 → 重复结果 — 1A   2B   3C](./assets/diagram.svg)

4. 在嵌套循环中，若要引用内层计数器，选择带编号的内层变量，如**重复索引 2**。

5. 让每轮以所需值结束。**重复结果**会按顺序汇集输出。将**快速查看**放到结束标记之后即可一次查看整个列表。
