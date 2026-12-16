---
name: raycast-ai-presets
title: "用预设复用模型、指令与工具"
description: "在保留对话内容的同时，为整段对话切换模型、指令和可用工具。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["AI Presets", "Create Preset", "Inherit", "AI Extensions", "AI与数据"]
sources:
  - title: "Presets · Raycast Manual"
    url: "https://manual.raycast.com/ai/presets"
  - title: "New in Raycast v2 · Raycast Manual"
    url: "https://manual.raycast.com/new-in-v2"
---

# 用预设复用模型、指令与工具

在保留对话内容的同时，为整段对话切换模型、指令和可用工具。

1. 在 Raycast Pro 运行 **Create Preset**，或在 **Settings → AI → Presets** 点 **Create New Preset**。

2. 设置 **Name & Icon**，把长期适用的规则写在 **Instructions**，本次的具体问题留到对话框中输入。

3. 在 **Model** 选 **Inherit** 沿用对话当前模型。若指定具体模型，使用此预设的对话将锁定该模型。

![Inherit → 跟随对话模型 · Specific model → 锁定预设所用模型 · Ask Anything → 解除当前预设](./assets/diagram.svg)

4. 选择可调用的 **AI Extensions**。若模型支持，在 **Advanced → Reasoning Effort** 设置推理强度。按 `⌘↩` 执行 **Save Preset**。

5. 在 **AI Chat** 用 `⌘K → Change Preset…` 选取预设。要解除当前预设，选 **Ask Anything**。

6. 编辑预设会影响所有使用它的对话。要独立调整，去 **Search Presets** 选 **Duplicate Preset**。绑定启动热键则用 **Configure Preset**。
