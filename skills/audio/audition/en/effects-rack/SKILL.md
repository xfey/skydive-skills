---
name: audition-effects-rack
title: "Effects Rack scope, order and pre-rendering"
description: "Place a chain on samples, clips or tracks, compare bypass states and cache expensive processing."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Effects Rack", "Clip Effects", "Track Effects", "Pre-render"]
sources:
  - title: "Using effects control in Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/effects-controls.html"
  - title: "Working with waveform editor and applying effects | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-waveform-editor.html"
  - title: "Applying effects while working on multitrack sessions | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
---

# Effects Rack scope, order and pre-rendering

Each rack runs up to 16 slots from top to bottom. Changing the order changes what the next processor receives.

1. Open `Window > Effects Rack`. Insert from a slot menu and drag slots to reorder. EQ before compression changes what drives the detector.

2. Use slot **Power** for individual bypass or main **Power** for the chain. **Mix** runs from 0% dry to 100% wet. Save a rack preset to recall the full order and settings.

![Effects Rack · Slots 1 → 16 · Waveform · Selection → Apply · Multitrack · Clip FX → Track FX](./assets/diagram.svg)

3. In Waveform, choose a selection or the entire file in **Process**, then **Apply**. Effects marked **(process)** run separately from the Effects menu.

4. In Multitrack, choose **Clip Effects** for local processing or **Track Effects** for all clips on the track. **FX Pre-Fader/Post-Fader** moves the track rack before or after sends and EQ as a unit.

5. For a track freeze, use **Pre-render Track** on audio tracks. It caches processing during pauses and refreshes after edits. Bus and Mix tracks lack this option.
