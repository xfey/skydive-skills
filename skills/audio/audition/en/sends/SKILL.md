---
name: audition-sends
title: "Parallel sends before and after the fader"
description: "Split a source into a main output and a separately panned send with independent or linked gain."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Sends", "Pre-Fader", "Post-Fader", "Bus"]
sources:
  - title: "Routing and EQ controls in a multitrack session | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
  - title: "Applying effects while working on multitrack sessions | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
  - title: "Learn and understand the default keyboard shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Parallel sends before and after the fader

An output selects the main path. A send taps a second path with its own volume and pan.

1. Add a bus under `Multitrack > Tracks`. Route the source **Output** and the bus output to **Mix**. For parallel reverb, keep the bus effect fully wet.

2. In `Window > Mixer` expand **Sends**. Enable the slot **Power**, select the bus in the send menu and adjust send **Volume** and **Pan**.

![Parallel send · Main + return · Pre-Fader · Send stays constant · Post-Fader · Send follows fade](./assets/diagram.svg)

3. Use **Pre-Fader** for a monitor feed that stays steady when the source fader moves. A reverb fed this way can continue receiving audio during a dry fade.

4. Use **Post-Fader** for a proportional return. Lowering the track 6 dB also lowers its send input 6 dB. Existing tails still decay normally.

5. **⌘**-drag a knob (Ctrl-drag) for fine steps or **Shift**-drag for coarse steps. The bus fader adjusts all its returns together.
