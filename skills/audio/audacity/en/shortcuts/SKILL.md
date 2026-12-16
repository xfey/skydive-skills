---
name: audacity-shortcuts
title: "Standard and Full shortcut sets"
description: "Search command bindings, switch presets and preserve custom assignments in XML."
app: audacity
app_name: "Audacity"
app_version: "3.6–3.7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Shortcuts", "Standard", "Full"]
sources:
  - title: "Audacity Manual · Shortcuts Preferences"
    url: "https://manual.audacityteam.org/man/keyboard_preferences.html"
  - title: "Audacity Manual · Commands and Keyboard Shortcut Reference"
    url: "https://manual.audacityteam.org/man/keyboard_shortcut_reference.html"
  - title: "Audacity 3.7.3 · zh_CN.po"
    url: "https://github.com/audacity/audacity/blob/Audacity-3.7.3/locale/zh_CN.po"
---

# Standard and Full shortcut sets

Commands with blank shortcuts still work from their menus. The manual marks Full-only bindings with *Extra*.

1. Open `Audacity > Preferences > Shortcuts` with **⌘,** (`Edit > Preferences > Shortcuts`, **Ctrl+P** on Windows/Linux).

2. In `Tree`, type part of a command or +J to find modified J keys. In `Key`, focus `Hotkey` and press a combination to find its owner.

3. Use `Export` to save custom bindings. Under `Defaults`, `Standard` includes `Split` **⌘I** (**Ctrl+I**).

![Split Standard + Full · Split New Full · Join Full](./assets/diagram.svg)

4. `Full` adds `Split New` **⌥⌘I** (**Ctrl+Alt+I**) and `Join` **⌘J** (**Ctrl+J**). Switching sets resets assignments.

5. For one change, select a row, press the combination in the entry box and click `Set`. `Clear` removes it. `Import` reads a saved XML map.
