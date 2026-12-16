---
name: raycast-quick-ai
title: "从主搜索向 Quick AI 提问"
description: "用 Tab 快速提问，对比不同模型的回答，再按需转入 AI Chat。"
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: zh-CN
os: [macos]
tags: ["Quick AI", "Tab", "Change Model", "Pro", "AI与数据"]
sources:
  - title: "Quick AI · Raycast Manual"
    url: "https://manual.raycast.com/ai/quick-ai"
  - title: "AI Chat · Raycast Manual"
    url: "https://manual.raycast.com/ai/ai-chat"
---

# 从主搜索向 Quick AI 提问

用 Tab 快速提问，对比不同模型的回答，再按需转入 AI Chat。

1. 使用 Raycast Pro 时，在 **Root Search** 输入问题后按 `Tab` 即发送给 **Quick AI**。搜索框为空时只打开输入界面。

2. 在输入框用 **Add Context** 或键入 `@` 添加上下文，再按 `↩` 提交。

3. 焦点在回答上时，`↩` 默认把答案粘贴到原 App。可在 **Settings → AI → Commands → Quick AI → Primary Action** 改为复制。

![Tab → 发送主搜索中的问题 · ⇧⌘R → 换模型重答 · ⌘J → 转入 AI Chat 继续](./assets/diagram.svg)

4. 按 `⌘R` 用原模型重新生成，或按 `⇧⌘R` 换一个模型回答同一问题。

5. 按 `⌘J` 带着对话历史、附件和模型转入 **AI Chat**。按 `⌘N` 开始新问题。

6. 若 `Tab` 被参数框接收，用 `⌘Esc` 回到主搜索。关闭 **Tab Shortcut** 只会隐藏提示。
