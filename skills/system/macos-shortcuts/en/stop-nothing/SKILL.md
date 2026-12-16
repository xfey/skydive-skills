---
name: macos-shortcuts-stop-nothing
title: "Stop and Output, Stop Shortcut and Nothing"
description: "Return early or break an implicit connection while keeping the next action runnable."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Stop Shortcut", "Stop and Output", "Nothing"]
sources:
  - title: "Shortcut completion · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/shortcut-completion-apda9578f70f/7.0/mac/26"
  - title: "Add filter parameters · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/add-filter-parameters-apdbdab3433f/7.0/mac/26"
---

# Stop and Output, Stop Shortcut and Nothing

Return early or break an implicit connection while keeping the next action runnable.

1. Search for **Stop Shortcut** and place it inside **If** to end the current shortcut on that path. Inside a loop it also ends the enclosing shortcut.

2. For an early return add **Stop and Output** and select the exact variable to send to the caller or macOS service.

3. Expand the action. When there is nowhere to send output, select **Respond**, **Copy to Clipboard** or **Do Nothing**.

![Stop Shortcut — End run · Stop and Output — Return value · Nothing — Continue empty](./assets/diagram.svg)

4. To continue without passing the last result, insert **Nothing** between the two actions. A second Find action can then fetch its own data.

5. An explicit Magic Variable still points to its source across **Nothing**. Control-click that token and choose **Clear** to remove the separate link.
