---
name: macos-shortcuts-menu-branches
title: "Choose from Menu and branch results"
description: "Route one choice to its own actions and merge results at End Menu."
app: macos-shortcuts
app_name: "Apple Shortcuts"
app_version: "macOS Sequoia 15 / Tahoe 26"
category: system
lang: en
os: [macos]
tags: ["Choose from Menu", "End Menu", "Menu Result"]
sources:
  - title: "Use the Choose from Menu action · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/use-the-choose-from-menu-action-apdd7bf369da/7.0/mac/26"
  - title: "Control the flow of actions · Apple Support"
    url: "https://support.apple.com/guide/shortcuts-mac/control-the-flow-of-actions-apd25a01237e/7.0/mac/26"
---

# Choose from Menu and branch results

Route one choice to its own actions and merge results at End Menu.

1. Search for **Choose from Menu** and enter a prompt. Rename the initial options and use **+** to add another option.

2. Each menu option creates a matching marker below. Drag the actions for that choice immediately below its marker and above the next one.

3. Insert a variable in a label to display a runtime value. The label describes a path and does not automatically become the result.

![Choose from Menu — One choice · Option A — Text → A · Option B — Text → B](./assets/diagram.svg)

4. To return the label itself, finish each branch with **Text** containing that value. Only the chosen branch executes.

5. Place shared actions below **End Menu** and use the menu result as input. For multiple choices from dynamic data use **Choose from List**.
