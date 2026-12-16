---
name: github-web-command-palette
title: "命令面板的范围与命令"
description: "用键盘切换存储库范围、查找资源并执行页面命令。"
app: github-web
app_name: "GitHub Web"
app_version: "GitHub.com"
category: web
lang: zh-CN
os: [macos, windows, linux]
tags: ["代码搜索", "Command Palette", "Feature preview", "Ctrl+K"]
sources:
  - title: "GitHub Docs · GitHub命令面板"
    url: "https://docs.github.com/zh/get-started/accessibility/github-command-palette"
  - title: "GitHub Docs · 键盘快捷方式"
    url: "https://docs.github.com/zh/get-started/accessibility/keyboard-shortcuts"
---

# 命令面板的范围与命令

1. 从头像菜单打开 **Feature preview**，若有 **GitHub Command Palette** 则启用。此预览功能默认关闭。

2. 按 **⌘K**（Windows/Linux 用 **Ctrl+K**）。在 Markdown 中改用 **⌘⌥K**（**Ctrl+Alt+K**），避免插入链接。

3. 查看左上路径，选中存储库按 Tab 缩小范围，用 Backspace 或 Delete 移除一级范围。

![/ → 库内文件 · ! → 项目 · > → 执行命令](./assets/command-palette.svg)

4. 面板内用 `/` 查文件、`!` 查项目，`@` 查帐户和存储库。

5. 键入 `>` 列出命令。即使修改了范围，议题和拉取请求命令仍作用于当前页面。

6. 用 ↑/↓ 和 Enter 前往目标。**⌘Enter**（**Ctrl+Enter**）在新标签页打开。Projects 有独立的命令面板。
