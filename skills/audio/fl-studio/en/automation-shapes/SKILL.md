---
name: fl-studio-automation-shapes
title: "Automation points, tension and LFO mode"
description: "Shape transitions, draw stepped modulation and multiply a curve by an oscillator."
app: fl-studio
app_name: "FL Studio"
app_version: "2024–2025"
category: audio
lang: en
os: [macos, windows]
tags: ["Tension", "Hold", "Pulse", "LFO"]
sources:
  - title: "Image-Line · Automation Clips - Playlist"
    url: "https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/playlist_automationclip.htm"
---

# Automation points, tension and LFO mode

1. In the Playlist (**F5**) turn Step off and right-click an Automation Clip line to add a point. Drag with **⇧** to preserve value, **⌘** (**Ctrl**) to preserve time or **⌥** (**Alt**) to bypass snap.

2. Drag the small middle handle vertically for tension. Right-click the handle to reset it. Right-click a point to change the shape of the segment leading into it.

3. Hold keeps the previous level until the jump. Smooth joins points gradually. Stairs and Smooth stairs use tension to change the number of steps.

![Hold → Jump at point · Smooth stairs → Rounded steps · LFO × ramp → Increasing depth](./assets/diagram.svg)

4. Choose Pulse for square pulses or Wave for sinusoidal movement. Drag tension to change repetition frequency. Enable Step to draw points at the current snap interval.

5. Enable Slide to shift all later points together when moving one point horizontally. Disable it to leave later points fixed. With Step off, right-click a point > `Delete` to remove it.

6. Double-click the clip and enable LFO. SPD sets speed, TENS changes the waveform and LVL sets depth. Center LVL to stop modulation. Enable Multiply to scale oscillation by the original envelope. Disabling LFO reveals that envelope again.
