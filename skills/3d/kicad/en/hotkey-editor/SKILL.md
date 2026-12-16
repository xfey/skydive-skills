---
name: kicad-hotkey-editor
title: "Command lookup and editor-specific hotkeys"
description: "Look up an action in the active editor, resolve conflicts and import earlier bindings."
app: kicad
app_name: "KiCad"
app_version: "9.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Project Manager", "List Hotkeys", "Preferences", "user.hotkeys", "Import Hotkeys"]
sources:
  - title: "KiCad 9.0 · Project Manager · Hotkey preferences"
    url: "https://docs.kicad.org/9.0/en/kicad/kicad.html#hotkey_preferences"
  - title: "KiCad 9.0 · Schematic Editor · Hotkeys"
    url: "https://docs.kicad.org/9.0/en/eeschema/eeschema.html#hotkeys"
  - title: "KiCad 9.0 · PCB Editor · Hotkeys"
    url: "https://docs.kicad.org/9.0/en/pcbnew/pcbnew.html#hotkeys"
---

# Command lookup and editor-specific hotkeys

Press **⌘F1** (**Ctrl+F1** on Windows/Linux) in a KiCad editor to list current hotkeys. Open **Preferences → Preferences → Hotkeys** to edit bindings.

- **Filter** by command name. Common actions apply across tools. Open the relevant editor to see its specific actions, including commands with no default shortcut.

- **Double-click** a row and press the new combination. A conflict prompt identifies an existing assignment that would be displaced.

![Find action · Assign keys · user.hotkeys](./assets/controls.svg)

- **Context** changes the active action. For example, **V** edits a symbol value on the schematic and places a via while routing on the board.

- **Import Hotkeys** loads a previous `user.hotkeys` file. Use the individual row’s context menu to undo a change without resetting the full keymap.
