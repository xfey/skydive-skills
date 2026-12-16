---
name: qgis-locator-shortcuts
title: "Locator prefixes and custom keyboard shortcuts"
description: "Scope a search to commands, layers or algorithms and bind a shortcut to a recurring action."
app: qgis
app_name: "QGIS"
app_version: "3.44"
category: data
lang: en
os: [macos, windows, linux]
tags: ["Locator", "Keyboard Shortcuts", "Actions", "Processing Algorithms"]
sources:
  - title: "QGIS 3.44 · QGIS interface"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/qgis_gui.html#locator-bar"
  - title: "QGIS 3.44 · QGIS configuration"
    url: "https://docs.qgis.org/3.44/en/docs/user_manual/introduction/qgis_configuration.html#keyboard-shortcuts"
---

# Locator prefixes and custom keyboard shortcuts

The search field at the left of the status bar routes a query by its first word.

1. Press **⌘K** (**Ctrl+K**). Type a prefix followed by a space. Double-click a filter in the empty search menu to insert its current prefix.

2. Use `.` for actions, `l` for project layers and `a` for Processing algorithms. For example, `. Filter` searches action names while `a Buffer` searches the toolbox.

![Search scopes](./assets/controls.svg)

3. For active-layer values type `f @field text`, replacing `field` with a real column. **Tab** accepts a suggested field. The magnifier menu opens **Locator** preferences for changing prefixes.

4. In **Settings → Keyboard Shortcuts** filter by action, choose **Change** and press the combination. **Set None** clears it and **Set Default** restores the shipped binding.
