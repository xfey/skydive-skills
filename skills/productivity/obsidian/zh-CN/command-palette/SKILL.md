---
name: obsidian-command-palette
title: "命令面板置顶与斜杠命令"
description: "用键盘执行命令，将常用命令置顶，也可在正文中直接调用。"
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: zh-CN
os: [macos, windows, linux]
tags: ["命令面板", "置顶命令", "斜杠命令"]
sources:
  - title: "Obsidian 帮助 · 命令面板"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E5%91%BD%E4%BB%A4%E9%9D%A2%E6%9D%BF.md"
  - title: "Obsidian 帮助 · 斜杠命令"
    url: "https://github.com/obsidianmd/obsidian-help/blob/master/zh/%E6%8F%92%E4%BB%B6/%E6%96%9C%E6%9D%A0%E5%91%BD%E4%BB%A4.md"
---

# 命令面板置顶与斜杠命令

命令面板随当前焦点列出可用命令，右侧显示已分配的快捷键。

1. 在`设置 > 核心插件`启用**命令面板**。按 `⌘P`（`Ctrl+P`），输入部分命令名，用 ↑/↓ 选中并回车。

2. 打开`设置 > 命令面板 > 置顶命令`，用**选择命令...**置顶命令。点旁边的 × 只取消置顶。

![调用命令的三种入口](./assets/command-palette.svg)

3. 从 1.8.3 起，空面板也优先显示最近命令。输入文字后会重新排序，较短的命令可能排在最近命令之前。

4. 在`核心插件`中另行启用**斜杠命令**。在行首或空白字符后输入 `/`，筛选并回车。按 `Esc` 或空格退出候选列表。
