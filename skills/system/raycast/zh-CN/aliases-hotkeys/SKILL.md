---
name: raycast-aliases-hotkeys
title: "设置别名和全局快捷键"
description: "偶尔使用的命令可设简短别名，常用命令则可从任意 App 直接唤起。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Configure Command", "Set Alias", "Set Hotkey", "Shortcuts", "启动器"]
sources:
  - title: "Command Aliases & Hotkeys · Raycast Manual"
    url: "https://manual.raycast.com/command-aliases-and-hotkeys"
  - title: "Search Bar · Raycast Manual"
    url: "https://manual.raycast.com/search-bar"
---

# 设置别名和全局快捷键

偶尔使用的命令可设简短别名，常用命令则可从任意 App 直接唤起。

1. 在 **Root Search** 选中 **Clipboard History**，按 `⌘K`，选 **Configure Command → Set Alias**，输入 `cb` 并按 `↩` 保存。

2. 完整别名会把命令排到首位，只输开头也能提高排名。别名以小写保存，从首字母开始匹配。

3. 带参数的命令可在别名后按 `Space` 进入首个输入框。`cb` 这类无参数的命令直接按 `↩` 运行。

![cb + ↩ → 打开剪贴板历史 · Alias + Space → 进入首个参数框 · Set Hotkey → 从其他 App 直接调用](./assets/diagram.svg)

4. 参数栏之间用 `←`、`→` 切换，表单字段之间用 `Tab`。焦点还在主搜索框时，`Tab` 可能会把查询发给 **Quick AI**。

5. 选 **Configure Command → Set Hotkey**，按下空闲的组合键并用 `↩` 确认。收起启动器后也能直接调用。

6. 两种触发方式可同时保留。在 **Settings → Shortcuts** 按 **Alias Set** 或 **Hotkey Set** 筛选并编辑已有绑定。
