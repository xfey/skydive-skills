---
name: macos-shortcuts-safari-javascript
title: "Run JavaScript on an active Safari webpage"
description: "Pass a live page through Services and return a value with completion()."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Run JavaScript on Webpage", "Safari", "completion()"]
sources:
  - title: "Intro to the Run JavaScript on Webpage action · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/intro-to-the-run-javascript-on-webpage-action-apd218e2187d/7.0/mac/26"
  - title: "Use the Run JavaScript on Webpage action · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-the-run-javascript-on-webpage-action-apdb71a01d93/7.0/mac/26"
  - title: "Advanced Shortcuts settings · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/advanced-shortcuts-settings-apdfeb05586f/7.0/mac/26"
---

# Run JavaScript on an active Safari webpage

Pass a live page through Services and return a value with completion().

1. Enable `Shortcuts > Settings > Advanced > Allow Running Scripts`. In the editor enable `Details > Use as Quick Action > Services Menu`.

2. Limit accepted types to **Safari webpages**. Search for **Run JavaScript on Webpage** and bind it to the active Safari tab or the incoming page.

3. Replace the example code with `completion(document.title)`. Convert DOM nodes to strings, numbers, arrays or plain objects before returning them.

![Safari Services — Safari webpage → JavaScript — document.title → completion() — Page title](./assets/diagram.svg)

4. From the open page choose `Safari > Services > [shortcut]` and respond to the page access prompt. A URL string alone lacks a live document.

5. Call `completion()` once when asynchronous work finishes. Long delays or dialogs can time out. For another script reuse the original page token as input.
