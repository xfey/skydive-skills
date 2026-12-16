---
name: macos-shortcuts-jxa
title: "Run JavaScript for Mac Automation (JXA)"
description: "Use the run handler to transform a list or query a scriptable Mac app."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Run JavaScript for Mac Automation", "JXA", "Automation"]
sources:
  - title: "Advanced Shortcuts settings · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/advanced-shortcuts-settings-apdfeb05586f/7.0/mac/26"
  - title: "Navigate the action list · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/navigate-the-action-list-apdc33e4f4da/7.0/mac/26"
  - title: "Dictionaries · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/dictionaries-apd43b69f337/7.0/mac/26"
---

# Run JavaScript for Mac Automation (JXA)

Use the run handler to transform a list or query a scriptable Mac app.

1. Enable `Shortcuts > Settings > Advanced > Allow Running Scripts`. Search for **Run JavaScript for Mac Automation** by typing `JavaScript`.

2. Select the input token in the action header. Keep `function run(input, parameters)` and place the script inside its braces.

3. For a supplied list use `return input.length` to return its size. JavaScript addresses the first element as `input[0]` when the list is nonempty.

![Input — A, B → run(input, parameters) — input.length → Return — 2](./assets/diagram.svg)

4. To query Finder use `return Application("Finder").name()`. macOS may request permission to control Finder under `Privacy & Security > Automation`.

5. Use **Quick Look** on the return value. JXA runs outside the Safari page context. For `document` and `completion()` choose **Run JavaScript on Webpage**.
