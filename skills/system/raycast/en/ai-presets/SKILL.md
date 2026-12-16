---
name: raycast-ai-presets
title: "Reuse a model, instructions and tools with Presets"
description: "Switch roles and tools mid-conversation or launch a new chat with a saved configuration."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["AI Presets", "Create Preset", "Inherit", "AI Extensions"]
sources:
  - title: "Presets · Raycast Manual"
    url: "https://manual.raycast.com/ai/presets"
  - title: "New in Raycast v2 · Raycast Manual"
    url: "https://manual.raycast.com/new-in-v2"
---

# Reuse a model, instructions and tools with Presets

Switch roles and tools mid-conversation or launch a new chat with a saved configuration.

1. In Raycast Pro run **Create Preset**, or open **Settings → AI → Presets** and click **Create New Preset**.

2. Set **Name & Icon** and write enduring rules in **Instructions**. Keep the current question for the chat composer.

3. Under **Model**, use **Inherit** to follow the chat’s current model. A specific model locks the choice while the preset is active.

![Inherit → Follow the chat model · Specific model → Lock for this preset · Ask Anything → Remove the preset](./assets/diagram.svg)

4. Select allowed **AI Extensions**. If the model supports it, set **Advanced → Reasoning Effort**. Press `⌘↩` for **Save Preset**.

5. In **AI Chat**, use `⌘K → Change Preset…` and pick the preset. Choose **Ask Anything** to remove it from the chat.

6. Editing a preset affects chats using it. In **Search Presets** choose **Duplicate Preset** for a separate variant or **Configure Preset** for a launch hotkey.
