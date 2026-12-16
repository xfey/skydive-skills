---
name: obs-studio-game-capture
title: "Game Capture targeting on Windows"
description: "Choose a fullscreen, fixed-window or hotkey target and control overlay and frame capture."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Game Capture", "Mode", "Limit capture framerate"]
sources:
  - title: "Game Capture Setup Guide"
    url: "https://obsproject.com/kb/game-capture-setup-guide"
  - title: "Game Capture Source"
    url: "https://obsproject.com/kb/game-capture-source"
  - title: "OBS Studio · win-capture · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/win-capture/data/locale/en-US.ini"
  - title: "OBS Studio · mac-capture · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-capture/data/locale/en-US.ini"
---

# Game Capture targeting on Windows

`Game Capture` targets rendered game frames on Windows. On macOS choose `macOS Screen Capture` and on Linux use a desktop or window capture backend.

1. In `Sources` click +, add `Game Capture` and open `Mode`. `Capture any fullscreen application` follows a fullscreen application. Switching away can suspend rendering in exclusive fullscreen.

2. Use `Capture specific window` for a windowed or borderless game. Select `Window` and narrow `Window Match Priority` to `Window title must match` when two windows share the same executable.

3. For `Capture foreground window with hotkey` bind `Capture foreground window` and `Deactivate capture` in `Settings > Hotkeys`. Focus the target before pressing the capture binding.

![Three ways to select a Windows game capture target](./assets/diagram.svg)

4. `Limit capture framerate` reduces redundant capture work when the game renders faster than OBS. It does not cap the game’s own rendering rate.

5. Enable `Capture third-party overlays (such as steam)` only when overlays should appear. If the application cannot be hooked, try `Window Capture` with Windows Graphics Capture.
