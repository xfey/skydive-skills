---
name: obsidian-plugin-management
title: "Core plugins, community plugins and Restricted mode"
description: "Control plugin availability per vault, distinguish installation from activation and isolate community extensions."
app: obsidian
app_name: "Obsidian"
app_version: "1.7+"
category: productivity
lang: en
os: [macos, windows, linux]
tags: ["Core plugins", "Community plugins", "Restricted mode", "Installed plugins"]
sources:
  - title: "Obsidian Help · Core plugins"
    url: "https://help.obsidian.md/plugins"
  - title: "Obsidian Help · Community plugins"
    url: "https://help.obsidian.md/community-plugins"
  - title: "Obsidian Help · Plugin security"
    url: "https://help.obsidian.md/plugin-security"
  - title: "Obsidian desktop UI strings"
    url: "https://github.com/obsidianmd/obsidian-translations/blob/master/translations/en.txt"
---

# Core plugins, community plugins and Restricted mode

Built-in features ship with Obsidian. Each vault keeps separate lists of active core and community plugins.

1. Open `Settings > Core plugins` and toggle a feature. Its commands become available in the appropriate context under `⌘P` (`Ctrl+P`). Plugins with options add a settings page.

2. In `Settings > Community plugins`, **Restricted mode** suspends community code while core commands remain available. The exit dialog offers **Exit Restricted mode** and **Allow community plugins**.

![Which plugins load in Restricted mode](./assets/plugin-management.svg)

3. For an optional extension leave Restricted mode, open **Browse**, select the plugin, click **Install** and then **Enable**. An installed extension can stay disabled.

4. Use **Installed plugins** to toggle one plugin, **Check for updates** to check versions or **Uninstall** to remove it. Turning Restricted mode back on reloads the vault without community plugins.
