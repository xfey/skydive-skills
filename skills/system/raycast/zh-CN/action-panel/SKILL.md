---
name: raycast-action-panel
title: "读懂操作面板并执行次要操作"
description: "先看选中结果对应的操作，再决定用回车键还是组合键。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Action Panel", "Primary Action", "Secondary Action", "⌘K", "启动器"]
sources:
  - title: "Action Panel · Raycast Manual"
    url: "https://manual.raycast.com/action-panel"
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
---

# 读懂操作面板并执行次要操作

先看选中结果对应的操作，再决定用回车键还是组合键。

1. 在 **Root Search** 用 `↑`、`↓` 选择结果，用 `⌘↑`、`⌘↓` 跨分组跳转。

2. 底栏会显示主要操作。按 `↩` 执行，选中文件时通常会直接打开文件。

3. 按 `⌘K` 打开 **Action Panel**，输入操作名的一部分，如 `path`，选中 **Copy Path** 后按 `↩` 即可复制路径。

![↩ → 主要操作 · ⌘↩ → 列表中的次要操作 · ⌘K → 查找当前结果可用的操作](./assets/diagram.svg)

4. 操作右侧列出相应快捷键。再按 `⌘K` 收起面板，当前选中项保持不变。

5. 在结果列表按 `⌘↩` 执行次要操作。例如 **Clipboard History** 以粘贴为主要操作时，按此键会复制条目。

6. 在表单里，`⌘↩` 用于提交。按 `Esc` 退回一层，按 `⌘Esc` 直接返回主搜索。
