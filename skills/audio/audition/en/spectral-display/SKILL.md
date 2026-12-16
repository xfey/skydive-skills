---
name: audition-spectral-display
title: "Spectral Frequency Display resolution and scale"
description: "Trade time detail for frequency separation and adjust the visible dynamic range."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Spectral Frequency Display", "FFT", "Decibel Range"]
sources:
  - title: "Display audio in the Waveform Editor with Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/displaying-audio-waveform-editor.html"
  - title: "Use Audition to analyze phase, frequency, & amplitude | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/analyzing-phase-frequency-amplitude.html"
  - title: "Learn and understand the default keyboard shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
  - title: "Using the visual keyboard shortcuts and customizing shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/workspace-and-setup/finding-customizing-shortcuts.html"
---

# Spectral Frequency Display resolution and scale

Read time left to right and frequency bottom to top. Brighter yellow indicates more energy at that time and frequency.

1. In Waveform use **⇧D** (Shift+D) for **Spectral Frequency Display**. Drag the divider to share space with the waveform. Double-click its handle to hide or reveal the display.

2. Open `Adobe Audition > Settings > Spectral Displays` (Windows `Edit > Preferences > Spectral Displays`). **Windowing Function** controls how much energy from one tone spreads into neighboring bands.

![Short window · Transient timing · Long window · Separate nearby tones · Log scale · More space for lows](./assets/diagram.svg)

3. Use **⌘⇧↑/↓** (Ctrl+Shift+Up/Down) for **Spectral Resolution**. Raise it to separate close tones. Lower it to locate short clicks in time.

4. Increase **Decibel Range** to expose quiet components. This changes display contrast only.

5. Use **⌥⌘↑/↓** (Ctrl+Alt+Up/Down) for a more logarithmic or linear ruler. Equal spacing in Hz makes integer harmonics easy to count.
