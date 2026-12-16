---
name: macos-shortcuts-input-fallback
title: "Shortcut Input and the no-input fallback"
description: "Configure the receive action for both selection-based and standalone runs."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Shortcut Input", "Stop and Respond", "Ask For", "Get Clipboard"]
sources:
  - title: "Limit the input for a shortcut · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/limit-the-input-for-a-shortcut-apd8195f96d6/7.0/mac/26"
  - title: "Variable types · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/variable-types-apdd2b316022/7.0/mac/26"
  - title: "Input types · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/input-types-apd7644168e1/7.0/mac/26"
---

# Shortcut Input and the no-input fallback

Configure the receive action for both selection-based and standalone runs.

1. Enable **Use as Quick Action** in **Details**. Click **Any** in the receive action, click **Clear**, then turn on only the accepted types.

2. On the **If there’s no input** line click **Continue**. Leaving it selected allows execution with an empty **Shortcut Input** variable.

3. Choose **Ask For** and select a type such as Images to prompt only on an empty launch. **Get Clipboard** supplies the current clipboard instead.

![Continue — Empty variable · Ask For — Pick a type · Get Clipboard — Current content](./assets/diagram.svg)

4. Choose **Stop and Respond** and fill **Response** to explain why execution ended before the first processing action.

5. Control-click a later text field and choose `Insert Variable > Shortcut Input` to reuse the original value even after the action chain has transformed it.
