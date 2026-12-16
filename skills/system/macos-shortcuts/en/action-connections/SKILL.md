---
name: macos-shortcuts-action-connections
title: "Action connections and intermediate previews"
description: "Trace implicit input and inspect a value before another action converts it."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Show Info", "Quick Look", "Input", "Output"]
sources:
  - title: "Action connections · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/action-connections-apda850ab0e1/7.0/mac/26"
  - title: "Test your actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/test-your-actions-apda75604f37/7.0/mac/26"
  - title: "Shortcut completion · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/shortcut-completion-apda9578f70f/7.0/mac/26"
---

# Action connections and intermediate previews

Trace implicit input and inspect a value before another action converts it.

1. Control-click a placed action’s upper-left icon and choose **Show Info**. Compare the output types with the next action’s accepted input.

2. A line connects adjacent cards when the lower action uses the upper result. A gap can indicate incompatible data or an action that fetches its own content.

3. Drag **Quick Look** onto the connection and press `⌘R`. Step through a list to distinguish multiple objects from one multiline string.

![Select Photos — 3 images → Quick Look — 3 previews → Convert Image — 3 JPEGs](./assets/diagram.svg)

4. If the receiver names an earlier variable, click that token and choose **Reveal**. Put the preview after the highlighted source instead.

5. Remove the preview with its ×. The editor still shows the final result below the stack. Dock runs need an explicit display action for a preview.
