---
name: macos-shortcuts-window-layout
title: "Find, move and resize windows across displays"
description: "Target the intended window before applying display, position and size controls."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Find Windows", "Move Window", "Resize Window"]
sources:
  - title: "What’s new in Shortcuts · Apple Support"
    url: "https://support.apple.com/en-us/101583"
  - title: "Add filter parameters · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/add-filter-parameters-apdbdab3433f/7.0/mac/26"
  - title: "Use list actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-list-actions-apd4dcacc115/7.0/mac/26"
---

# Find, move and resize windows across displays

Target the intended window before applying display, position and size controls.

1. Add **Find Windows** and click **Add Filter**. Match the owning app and add a title condition to distinguish its open documents.

2. Use **Choose from List** if several windows match. Keep the chosen window token for both layout actions.

3. Add **Move Window**, select the window and choose the display destination to transfer it to a connected screen.

![Find Windows — App + title → Move Window — Display 2 → Resize Window — 960 × 720](./assets/diagram.svg)

4. Use **Resize Window** with a preset or custom width and height. An app’s minimum window size can constrain the result.

5. For edge alignment, apply a final **Move Window** after resizing. Choose the position on the new screen so alignment uses the final dimensions.
