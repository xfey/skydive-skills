---
name: raycast-ai-commands
title: "用选中文字创建可复用的 AI 命令"
description: "在提示词里引用运行时输入，决定结果是否直接覆盖选区。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Create AI Command", "AI Commands", "Replace Selection", "Prompt", "AI与数据"]
sources:
  - title: "AI Commands · Raycast Manual"
    url: "https://manual.raycast.com/ai/ai-commands"
  - title: "Dynamic Placeholders · Raycast Manual"
    url: "https://manual.raycast.com/dynamic-placeholders"
---

# 用选中文字创建可复用的 AI 命令

在提示词里引用运行时输入，决定结果是否直接覆盖选区。

1. 在 Raycast Pro 运行 **Create AI Command**。若要修改内置命令，先从 **Search AI Commands** 选中它并按 `⌘D` 复制。

2. 设置 **Name & Icon**。在 **Prompt** 输入 `{` 插入占位符，例如 `Translate {selection} into {argument name="Language"}`。

3. `{selection}` 读取前台 App 的选中文字，`{clipboard}` 读取最近复制的文本，`{argument}` 会在运行时要求填写参数。

![{selection} → 前台选中文字 · {clipboard} → 最近复制的文本 · {argument} → 运行时填写](./assets/diagram.svg)

4. **Model** 选 **Default** 时沿用 **Settings → AI → Models & Providers → AI Commands** 的配置。也可单独为这条命令指定模型。

5. 在 **Output Behavior** 选 **Open in Raycast** 可先查看回答。选 **Replace Selection** 会直接改写可编辑选区。

6. 按 `⌘↩` 保存。选中原文，从主搜索调用命令并填写语言。要调整提示词，在 **Search AI Commands** 中按 `⌘E`。
