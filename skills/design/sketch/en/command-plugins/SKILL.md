---
name: sketch-command-plugins
title: "Command Bar and plugin management"
description: "Find commands, customize the launcher, update plugins and isolate failures in Safe Mode."
app: sketch
app_name: "Sketch"
app_version: "2026.4"
category: design
lang: en
os: [macos]
tags: ["Command Bar", "plugins", "Safe Mode", "shortcuts"]
sources:
  - title: "The Command Bar"
    url: "https://www.sketch.com/docs/interface-and-settings/the-mac-app-interface/the-command-bar/"
  - title: "Managing plugins"
    url: "https://www.sketch.com/docs/interface-and-settings/plugins/"
  - title: "Disabling and uninstalling Plugins"
    url: "https://www.sketch.com/docs/interface-and-settings/mac-app-settings/plugins/"
  - title: "Mac app shortcuts"
    url: "https://www.sketch.com/docs/shortcuts/mac/"
---

# Command Bar and plugin management

Press **⌘K** in a document to open the Command Bar. To assign ⌘/ or another shortcut, record it in **Sketch → Settings → General → Command Bar**.

- Type a menu command or plugin action. Use arrows and **Return** to run it. The results show shortcuts. **⌃⇧R** repeats the last plugin.

- For components press **C** or **Y**. During replacement (**⌥⌘R**), **⌘F** filters by group or Library and **⌘P** preserves dimensions. Outside this picker ⌘P opens Preview.

![Command search launches actions while plugin settings control availability](./assets/command-plugins.svg)

- **Plugins → Manage Plugins… → Get Plugins** opens the directory. Double-click a downloaded plugin to install it. Mac App Store builds cannot run plugins.

- In **Settings → Plugins**, clear a checkbox to disable a plugin. Control-click for uninstall or Finder options. **Update All** installs available plugin updates.

- If Sketch hangs on launch, hold **⇧** while reopening for Safe Mode. A normal restart restores plugin loading. Disable the suspect plugin separately to keep it off.
