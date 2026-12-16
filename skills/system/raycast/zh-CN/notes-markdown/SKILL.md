---
name: raycast-notes-markdown
title: "用 Markdown 排版笔记和勾选任务"
description: "在悬浮编辑器里结合行首标记、行内快捷键与格式菜单排版。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Raycast Notes", "Markdown", "Format", "Task List", "常用工具"]
sources:
  - title: "Notes · Raycast Manual"
    url: "https://manual.raycast.com/notes"
---

# 用 Markdown 排版笔记和勾选任务

在悬浮编辑器里结合行首标记、行内快捷键与格式菜单排版。

1. 运行 **Raycast Notes**。输入 `/` 浏览可插入的块，或用 `⌘K → Format` 查看格式操作。

2. 在行首输入 `#`、`##` 或 `###` 再按空格生成标题。`⌥⌘2` 可直接应用二级标题。

3. 行首输入 `[ ]` 再按空格生成未完成任务。`⇧⌘9` 创建任务列表。光标停在任务行时，`⌘↩` 切换完成状态。

![## + Space → 二级标题 · 空复选框 → 未勾选任务 · ⌘↩ → 切换当前任务状态](./assets/diagram.svg)

4. `⇧⌘7` 生成有序列表，`⇧⌘8` 生成项目符号列表，`⇧⌘B` 生成引用块。

5. 选中文字后按 `⌘B` 加粗，`⌘E` 改为行内代码。独立代码块用 `⌥⌘C`。

6. 选中文字后按 `⌘L` 填写链接地址。链接有单独的快捷键，在斜杠菜单里找不到。
