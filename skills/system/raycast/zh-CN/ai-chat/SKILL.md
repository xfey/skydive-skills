---
name: raycast-ai-chat
title: "检索、分支与整理 AI 对话"
description: "在当前对话或整个历史中检索内容，另开分支尝试不同方向。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["AI Chat", "Branch Chat", "Find in Chat", "Pro", "AI与数据"]
sources:
  - title: "AI Chat · Raycast Manual"
    url: "https://manual.raycast.com/ai/ai-chat"
  - title: "New in Raycast v2 · Raycast Manual"
    url: "https://manual.raycast.com/new-in-v2"
---

# 检索、分支与整理 AI 对话

在当前对话或整个历史中检索内容，另开分支尝试不同方向。

1. 用 Raycast Pro 运行 **AI Chat**。按 `⌘N` 新建对话，输入时按 `⇧↩` 换行。

2. 输入框为空时按 `↑` 可编辑上一条提问。只想重新生成回答时用 `⌘R`。

3. 按 `⌘F` 打开 **Find in Chat**，用 `↩` 和 `⇧↩` 前后跳转匹配项，按 `Esc` 收起查找栏。

![⌘F → 搜索当前对话 · Sidebar search → 跨对话检索 · Branch Chat → 沿用截至此处的内容](./assets/diagram.svg)

4. 侧栏搜索可跨对话匹配标题和正文。按住 `⌘` 显示编号，用 `⌘1` 至 `⌘9` 快速跳转。

5. 打开目标消息的操作菜单，选 **Branch Chat**。新对话继承截至该处的内容，原有对话仍可继续使用。

6. 将对话拖到 **Pinned**、某个项目或 **Archived**。在 **Settings → AI → Chat → Auto-Archive Chats** 设置闲置多久自动归档。
