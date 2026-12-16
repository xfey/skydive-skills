---
name: raycast-menu-items
title: "Search the frontmost app’s menu bar"
description: "Run nested macOS menu actions by name while keeping the document selection intact."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["Search Menu Bar Items", "Search Menu Items", "Accessibility"]
sources:
  - title: "Navigation · Raycast Manual"
    url: "https://manual.raycast.com/navigation"
  - title: "Command Aliases & Hotkeys · Raycast Manual"
    url: "https://manual.raycast.com/command-aliases-and-hotkeys"
---

# Search the frontmost app’s menu bar

Run nested macOS menu actions by name while keeping the document selection intact.

1. Focus the target window first. Select the cells, text or objects that the menu command will act on.

2. Run **Search Menu Bar Items** from Raycast. The results come from the frontmost app’s menu bar, including its submenus.

3. When prompted, enable Raycast in **System Settings → Privacy & Security → Accessibility**. macOS 27 calls this **Device Control and Data Access**.

![Frontmost app → Read the current menus · Export as PDF → Match the visible label · ↩ → Run in the focused window](./assets/diagram.svg)

4. Type the label as displayed by that app, such as `Export as PDF`. With a localized app, search in its menu language.

5. Highlight the match and press `↩`. A disabled item follows the app’s state. Return to the document and adjust the selection to enable it.

6. For direct access, select the Raycast command in Root Search and use `⌘K → Configure Command → Set Hotkey`. One binding follows whichever app has focus.
