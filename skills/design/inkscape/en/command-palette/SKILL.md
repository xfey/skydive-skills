---
name: inkscape-command-palette
title: "Command Palette and shortcut maps"
description: "Find a command by name and distinguish menu shortcuts from canvas modifiers."
app: inkscape
app_name: "Inkscape"
app_version: "1.4+"
category: design
lang: en
os: [macos, windows, linux]
tags: ["Command Palette", "?", "Keyboard", "Modifiers"]
sources:
  - title: "Inkscape · Guide · Customizing Keyboard Shortcuts"
    url: "https://inkscape-manuals.readthedocs.io/en/latest/custom-keyboard-shortcuts.html"
  - title: "Inkscape · 1.4.2 source · command-palette.cpp"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/src/ui/dialog/command-palette.cpp"
  - title: "Inkscape · Default shortcuts"
    url: "https://gitlab.com/inkscape/inkscape/-/blob/INKSCAPE_1_4_2/share/keys/inkscape.xml"
---

# Command Palette and shortcut maps

Find a command by name and distinguish menu shortcuts from canvas modifiers.

1. Focus the canvas and press **?** for **View → Command Palette**. Leave text editing first so the question mark does not enter the text.

2. Type part of an action name. Use **↑/↓** and **Enter** to run the highlighted result. **Esc** dismisses the search.

![Command Palette and shortcut maps · Command Palette · Action search · Run action](./assets/controls.svg)

3. The default map uses a primary accelerator, normally **⌘** on native macOS (**Ctrl** on Windows/Linux). Check the menu for builds or profiles using **Control** on Mac.

4. Open **Preferences → Interface → Keyboard** to search bindings. Canvas modifiers such as **Control** for constrained drags have separate settings. **⌥** corresponds to **Alt**.
