---
name: macos-finder-info-inspector
title: "显示简介、摘要信息与动态检查器"
description: "区分固定的单项窗口、多项合计和跟随选择刷新的面板。"
app: macos-finder
app_name: "Apple Finder"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: zh-CN
os: [macos]
tags: ["显示简介", "显示摘要信息", "显示检查器"]
sources:
  - title: "获取文件、文件夹和磁盘信息 · Apple 支持"
    url: "https://support.apple.com/zh-cn/guide/mac-help/mchlp1774/mac"
  - title: "Mac 键盘快捷键 · Apple 支持"
    url: "https://support.apple.com/zh-cn/102650"
---

# 显示简介、摘要信息与动态检查器

区分固定的单项窗口、多项合计和跟随选择刷新的面板。

1. `文件 > 显示简介`（`⌘I`）为所选项目打开固定的简介窗口。展开“通用”可对比种类、大小和位置。

2. 少量多选时，`⌘I` 通常分别打开窗口。大量选择时，访达可能自动改用汇总显示。

3. 要明确查看合计，多选后按住 `⌃` 选取`文件 > 显示摘要信息`（`⌃⌘I`）。文件夹大小可能需要等待计算。

![⌘I → A   │   B   │   C · ⌃⌘I → A + B + C   →   合计 · ⌥⌘I → A   →   B   →   C](./assets/diagram.svg)

4. 按住 `⌥` 打开“文件”，选取“显示检查器”（`⌥⌘I`）。保持浮动面板打开，回到文件列表，用方向键逐项检查。

5. 检查器随当前选择更新。用 `⇧` 扩展选择可同时查看连续多项。更改共用属性前先看选中数量。

6. 在检查器旁保留一个 `⌘I` 固定窗口，切换所选项目时就能始终与同一基准项对照。
