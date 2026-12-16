---
name: macos-shortcuts-menu-bar-dock
title: "菜单栏、程序坞启动器与小组件"
description: "为单个快捷指令或有序精选集选择常驻入口。"
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["固定在菜单栏", "添加到程序坞", "编辑快捷指令"]
sources:
  - title: "从另一个 App 启动快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd163eb9f95/7.0/mac/26"
  - title: "从 App 运行快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd5ba077760/7.0/mac/26"
  - title: "从小组件运行快捷指令 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/shortcuts-mac/apd029b36d05/7.0/mac/26"
---

# 菜单栏、程序坞启动器与小组件

为单个快捷指令或有序精选集选择常驻入口。

1. 在编辑器中勾选`详细信息 > 固定在菜单栏`。点按菜单栏中的“快捷指令”图标并选取快捷指令。取消勾选即可移除固定。

2. 在资料库中选中快捷指令，选`文件 > 添加到程序坞`。macOS 在 `~/Applications` 中创建启动 App，并将图标添加到程序坞。

3. 点按启动器即可运行对应快捷指令。若不需要单独图标，按住 Control 键点按程序坞中的“快捷指令”App，选**运行快捷指令**。

![菜单栏 — 固定在菜单栏 · 程序坞 — 添加到程序坞 · 小组件 — 快捷指令或文件夹](./assets/diagram.svg)

4. 点按菜单栏日期，选`编辑小组件 > 快捷指令`。按住 Control 键点按已放置的小组件，选**编辑快捷指令**以指定单项或文件夹。

5. 从菜单栏或程序坞点按运行时不会传入当前 App 的选区。文件夹小组件只显示前几项，可在资料库中重排快捷指令来调整显示内容。
