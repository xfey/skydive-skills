---
name: fl-studio-workspace
title: "Workspace focus, scaling and UI language"
description: "Cycle editor windows, detach plugins and switch FL Studio’s display language."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["General settings", "Detached", "GUI scaling"]
sources:
  - title: "Image-Line · General settings"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/envsettings_general.htm"
  - title: "Image-Line · Keyboard & Mouse Shortcuts"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/basics_shortcuts.htm"
  - title: "Image-Line · Plugin Wrapper"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/plugins/wrapper.htm"
  - title: "FL Studio 中文官网 · 简体中文界面设置"
    url: "https://www.flstudiochina.com/news/fl-208zh.html"
---

# Workspace focus, scaling and UI language

1. Open `Options > General settings > Language`. Choose Chinese (zh) for Simplified Chinese or English and follow the restart prompt. Note names has a separate selector.

2. Under General settings set Main GUI scaling to System to follow display scaling. Pop-ups and Toolbars can follow Main or use independent sizes after restart.

3. Use **F6** for Channel Rack, **F7** for its selected Channel’s Piano Roll, **F5** for Playlist and **F9** for Mixer. **Tab** cycles nested windows. Click inside an editor before using its local shortcuts.

![F6 → F7 → Channel → Notes · F5 / F9 → Arrange / Mix · Detached → Second display](./assets/diagram.svg)

4. Open a plugin’s wrapper menu > `Detached` to move it outside the main frame. General settings > Detach all new plugins applies to plugins opened subsequently.

5. Use **⌥F12** (**Alt+F12**) to close plugin windows, **⌘F12** (**Ctrl+F12**) to keep the focused window, or **F12** to clear the workspace. Closing a plugin window leaves its processing active.
