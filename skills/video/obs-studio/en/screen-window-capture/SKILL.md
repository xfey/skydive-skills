---
name: obs-studio-screen-window-capture
title: "Display, application and window capture"
description: "Choose a capture boundary and switch between ScreenCaptureKit, Windows Graphics Capture and Linux backends."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["macOS Screen Capture", "Display Capture", "Window Capture", "PipeWire"]
sources:
  - title: "Window Capture Sources"
    url: "https://obsproject.com/kb/window-capture-sources"
  - title: "macOS Screen Capture Source"
    url: "https://obsproject.com/kb/macos-screen-capture-source"
  - title: "OBS Studio · mac-capture · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/mac-capture/data/locale/en-US.ini"
  - title: "OBS Studio · win-capture · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/plugins/win-capture/data/locale/en-US.ini"
  - title: "OBS Studio 31.0 · win-capture · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/31.0.0/plugins/win-capture/data/locale/en-US.ini"
---

# Display, application and window capture

A display includes overlapping windows. A window targets one surface. Application capture on macOS can include several windows owned by one app.

1. On macOS grant screen recording access. In `Sources` click + and select `macOS Screen Capture`. This uses ScreenCaptureKit. Under `Method` choose `Display Capture`, `Window Capture` or `Application Capture` on supported systems.

2. For a display select `Display` and optionally `Hide OBS from capture`. For a single app select `Application`. On macOS 13+ check the mixer for captured audio before adding another audio source.

3. On Windows use `Display Capture` for a monitor or `Window Capture` for one window. Start with `Capture Method` set to `Automatic`. Try `Modern (WGC)` for accelerated content, or `Legacy (BitBlt)` for older windows.

![Capture includes all windows, both A windows, or one A window](./assets/diagram.svg)

4. Windows Graphics Capture uses WinRT and appears as `Windows 10 (1903 and up)` in OBS 31. For changing document titles, `Window Match Priority` can fall back to the executable, which may match a sibling window.

5. On Linux use `Screen Capture (PipeWire)` with the portal picker under Wayland. X11 offers `Display Capture (XSHM)` and `Window Capture (Xcomposite)`.
