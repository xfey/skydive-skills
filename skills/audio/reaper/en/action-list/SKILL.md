---
name: reaper-action-list
title: "Action List sections and shortcut scope"
description: "Find commands by name or binding and decide which window receives a shortcut."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Action List", "Section", "Shortcuts", "Global"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 299"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=299"
  - title: "REAPER Videos · Multiple Main Keyboard Sections"
    url: "https://www.reaper.fm/videos.php#tT7sjrBlcVA"
---

# Action List sections and shortcut scope

1. Press **?** or open `Actions > Show action list…`. Set `Section` before searching. Each section has its own action set and shortcut assignments.

2. Choose `Main` for tracks and arrange items, `MIDI Editor` for piano roll events or `Media Explorer` for preview and insertion commands.

3. Enter distinctive words in `Filter`. Select the result and click `Run` to execute it. `Find shortcut…` looks up the command currently assigned to a key.

![Focus selects a section](./assets/diagram.svg)

4. Under `Shortcuts for selected action` click `Add…` and press the combination. Read any conflict prompt before replacing a binding in that section.

5. Use normal scope for focus-specific keys. A `Global` shortcut can override other sections. `Global + text fields` also intercepts keystrokes during text entry.

6. Remove an individual assignment by selecting its shortcut and clicking `Delete`. Use `Import/export` to save bindings and custom actions as a `.ReaperKeyMap`.
