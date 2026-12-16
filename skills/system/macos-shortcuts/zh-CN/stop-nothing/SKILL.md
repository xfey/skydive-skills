---
name: macos-shortcuts-stop-nothing
title: "停止并输出、停止快捷指令与无"
description: "提前返回结果，或仅切断隐式连接并继续运行。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["停止快捷指令", "停止并输出", "无"]
sources:
  - title: "快捷指令完成 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apda9578f70f/7.0/mac/26"
  - title: "添加过滤参数 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apdbdab3433f/7.0/mac/26"
---

# 停止并输出、停止快捷指令与无

提前返回结果，或仅切断隐式连接并继续运行。

1. 搜索**停止快捷指令**并放入**如果**分支，条件成立时结束当前快捷指令。在循环内使用也会结束整个快捷指令。

2. 要提前返回，添加**停止并输出**，明确选择要传给调用方或 macOS 服务的变量。

3. 展开操作。若没有接收输出的位置，选取**回应**、**拷贝至剪贴板**或**不执行任何操作**。

![停止快捷指令 — 结束运行 · 停止并输出 — 返回指定值 · 无 — 以空输入继续](./assets/diagram.svg)

4. 若需继续执行但不传入上一个结果，在两个操作之间插入**无**。第二个查找操作便可自行获取数据。

5. 即使隔着**无**，明确指定的魔法变量仍指向其来源。按住 Control 键点按记号并选**清除**，才能解除这条引用。
