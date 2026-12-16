---
name: macos-shortcuts-runtime-input
title: "Ask Each Time and typed input prompts"
description: "Prompt for one action parameter or capture one answer for repeated use."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Ask Each Time", "Ask for Input", "Magic Variable"]
sources:
  - title: "Use the Ask for Input action · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-the-ask-for-input-action-apd68b5c9161/7.0/mac/26"
  - title: "Use the Ask Each Time variable · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-the-ask-each-time-variable-apd8b28e2166/7.0/mac/26"
  - title: "Use variables · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-variables-apdd02c2780c/7.0/mac/26"
---

# Ask Each Time and typed input prompts

Prompt for one action parameter or capture one answer for repeated use.

1. Control-click a parameter such as a **Repeat** count. Choose **Ask Each Time** to defer the setting until execution reaches that card.

2. For a text insertion point choose `Insert Variable > Ask Each Time`. Inside a loop this can produce a fresh prompt on each pass.

3. To collect a reusable answer, search for **Ask for Input** and enter the question. Click the type to choose text, number, date or time.

![Ask Each Time — One setting · Ask for Input — Number • Date · Magic Variable — Reuse answer](./assets/diagram.svg)

4. Expand the card to prefill a default answer. For text, turn off **Allow Multiple Lines** when Return should finish a single line.

5. Place the prompt before a loop and select its Magic Variable inside the loop. A number answer exposes numeric comparisons in **If**.
