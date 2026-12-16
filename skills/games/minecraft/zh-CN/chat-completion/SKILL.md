---
name: minecraft-chat-completion
title: "聊天栏命令补全"
description: "补全参数、调用历史命令并判读语法提示。"
app: minecraft
app_name: "Minecraft"
app_version: "Java Edition 1.21.8"
category: games
lang: zh-CN
os: [macos, windows, linux]
tags: ["聊天", "命令", "控制", "Tab"]
sources:
  - title: "Minecraft Wiki · 聊天"
    url: "https://zh.minecraft.wiki/w/%E8%81%8A%E5%A4%A9"
  - title: "Minecraft Wiki · 命令"
    url: "https://zh.minecraft.wiki/w/%E5%91%BD%E4%BB%A4"
  - title: "Minecraft Wiki · 控制"
    url: "https://zh.minecraft.wiki/w/%E6%8E%A7%E5%88%B6"
---

# 聊天栏命令补全

按 `T` 打开聊天栏，或按 `/` 自动输入斜杠。Java 版显示当前玩家可用的匹配命令。

- 输入 `/loc` 等前缀。列表出现时用方向键高亮候选，按 `Tab` 插入。`Shift+Tab` 反向切换。

- 输入空格查看下一参数。用法提示中尖括号表示必填，方括号表示可选。输入具体值时省略这些提示括号。

![输入 · /loc · 补全 · /locate · 空格 · 选择下一参数](./assets/chat-completion.svg)

- 选择器和物品组件语法中的实际方括号要保留。红色片段或报错指针标出解析失败处，有时位于未填完的参数之后。

- `Enter` 提交，`Esc` 关闭而不发送。收起建议列表后用 `↑` 和 `↓` 调用历史记录。按 `⌘V`（Windows/Linux 为 `Ctrl+V`）粘贴。

- `/help locate` 显示可用语法。缺少管理命令时检查玩家权限与服务器版本。
