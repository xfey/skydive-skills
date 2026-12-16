---
name: raycast-system-actions
title: "Lock, sleep and toggle Mac settings"
description: "Pick the scope of a system action, from sleeping only the displays to changing audio output levels."
app: raycast
app_name: "Raycast"
app_version: "Raycast 2 for Mac"
category: system
lang: en
os: [macos]
tags: ["System Actions", "Sleep", "Toggle Bluetooth", "Set Volume"]
sources:
  - title: "System Commands · Raycast Manual"
    url: "https://manual.raycast.com/system-commands"
  - title: "Deeplinks · Raycast Manual v1"
    url: "https://manual.raycast.com/v1/deeplinks"
---

# Lock, sleep and toggle Mac settings

Pick the scope of a system action, from sleeping only the displays to changing audio output levels.

1. Search **System Actions** commands by name in Root Search. **Lock Screen** locks the session. **Sleep Displays** powers down the screens. **Sleep** puts the Mac to sleep.

2. Run **Toggle System Appearance** to switch light and dark modes. **Toggle Hidden Files** changes visibility in Finder. File Search has its own indexing setting.

3. **Toggle Bluetooth** switches the radio on or off. A connected Bluetooth keyboard or mouse will disconnect when Bluetooth turns off.

![Lock Screen → Require unlock · Sleep Displays → Displays only · Sleep → Entire Mac](./assets/diagram.svg)

4. Use **Toggle Mute** to silence the speaker. **Turn Volume Up** and **Turn Volume Down** step the level. **Set Volume** takes a value, while **Set Volume to 50%** jumps directly.

5. Run **Open Trash** to review contents before **Empty Trash** permanently removes them. For a frequent toggle choose `⌘K → Configure Command → Set Hotkey`.

6. For visual feedback, the Mac v1 manual documents Confetti as the special URL `raycast://confetti`. Open that URL from a browser or Shortcuts.
