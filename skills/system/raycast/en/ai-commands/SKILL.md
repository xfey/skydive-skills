---
name: raycast-ai-commands
title: "Turn selected text into a reusable AI Command"
description: "Build a prompt with runtime inputs and decide whether the result replaces the selection."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Create AI Command", "AI Commands", "Replace Selection", "Prompt"]
sources:
  - title: "AI Commands · Raycast Manual"
    url: "https://manual.raycast.com/ai/ai-commands"
  - title: "Dynamic Placeholders · Raycast Manual"
    url: "https://manual.raycast.com/dynamic-placeholders"
---

# Turn selected text into a reusable AI Command

Build a prompt with runtime inputs and decide whether the result replaces the selection.

1. Run **Create AI Command** with Raycast Pro. For a variation on a built-in command, open **Search AI Commands** and use `⌘D` to duplicate it.

2. Set **Name & Icon**. In **Prompt**, type `{` to insert a placeholder. Try `Translate {selection} into {argument name="Language"}`.

3. `{selection}` reads the frontmost app’s highlight, `{clipboard}` uses the latest copied text and `{argument}` asks for a value at launch.

![{selection} → Highlighted text · {clipboard} → Latest copy · {argument} → Prompt at launch](./assets/diagram.svg)

4. Under **Model**, **Default** follows **Settings → AI → Models & Providers → AI Commands**. Choose a specific model to override it for this command.

5. Choose **Output Behavior → Open in Raycast** to review the answer. **Replace Selection** writes directly into the editable selection.

6. Save with `⌘↩`. Highlight the source text, invoke the saved name in Root Search and fill the language field. Use `⌘E` in **Search AI Commands** to refine the prompt.
