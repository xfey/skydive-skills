---
name: raycast-quick-ai
title: "Send a Root Search question to Quick AI"
description: "Use Tab for a one-off question, compare models and move the conversation into AI Chat."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Quick AI", "Tab", "Change Model", "Pro"]
sources:
  - title: "Quick AI · Raycast Manual"
    url: "https://manual.raycast.com/ai/quick-ai"
  - title: "AI Chat · Raycast Manual"
    url: "https://manual.raycast.com/ai/ai-chat"
---

# Send a Root Search question to Quick AI

Use Tab for a one-off question, compare models and move the conversation into AI Chat.

1. With Raycast Pro, type a question in **Root Search** and press `Tab` to send it to **Quick AI**. An empty search opens the composer without sending.

2. In the composer use **Add Context** or type `@` to attach context before pressing `↩` to submit.

3. On the answer, `↩` pastes into the previous app by default. Switch to copying in **Settings → AI → Commands → Quick AI → Primary Action**.

![Tab → Send Root Search text · ⇧⌘R → Try a different model · ⌘J → Continue in AI Chat](./assets/diagram.svg)

4. Press `⌘R` to regenerate with the same model or `⇧⌘R` to pick another model for this answer.

5. Use `⌘J` to continue in **AI Chat** with history, attachments and model intact. Use `⌘N` for a fresh question.

6. If an argument field captures `Tab`, return to Root Search with `⌘Esc`. Hiding **Tab Shortcut** only hides the hint.
