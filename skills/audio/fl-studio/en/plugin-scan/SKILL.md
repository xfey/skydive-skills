---
name: fl-studio-plugin-scan
title: "Plugin Manager scans and favorites"
description: "Find VST3, AU and CLAP plugins, verify instrument types and populate the Plugin Picker."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Plugin Manager", "Verify plugins", "VST3", "AU", "CLAP"]
sources:
  - title: "Image-Line · Installing Plugins"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_externalplugins.htm"
  - title: "Image-Line · Plugin Standards"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins_supported.htm"
---

# Plugin Manager scans and favorites

1. Open `Options > Manage plugins`. In Plugin Manager inspect Plugin search paths. Use system locations for VST3, macOS Audio Units and CLAP. Add custom VST2 folders with the folder + button.

2. Choose a build available on both platforms for project exchange. AU runs on macOS. FL Studio added CLAP support in 2024.1.

3. Select Verify plugins and click Find installed plugins. Verification loads plugins to classify generators and effects. Enable Rescan previously verified plugins after updating a plugin.

![Scan → Installed plugins · Verify → Generators / Effects · Favorite → Plugin Picker · F8](./assets/diagram.svg)

4. Open `Browser > Plugin database > Installed`. Look under `Generators > New` or `Effects > New`. Drag instruments to **F6** and effects to a slot in the Mixer (**F9**).

5. Mark a favorite in Plugin Manager for the add menus and **F8** picker. To store a thumbnail and initial settings, open the target database category and choose `Wrapper menu > Add to plugin database (flag as favorite)`.
