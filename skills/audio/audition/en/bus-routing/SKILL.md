---
name: audition-bus-routing
title: "Track groups, bus faders and the Mix output"
description: "Group track outputs under a shared gain stage and place effects on either side of the track fader."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Bus Track", "Mixer", "Mix Track", "Pre-Fader"]
sources:
  - title: "Use basic multitrack controls for Adobe Audition | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/basic-multitrack-controls.html"
  - title: "Routing and EQ controls in a multitrack session | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/multitrack-routing-eq-controls.html"
  - title: "Applying effects while working on multitrack sessions | Audition"
    url: "https://helpx.adobe.com/audition/desktop/applying-effects/applying-effects-multitrack-editor.html"
  - title: "Learn and understand the default keyboard shortcuts | Audition"
    url: "https://helpx.adobe.com/audition/desktop/keyboard-shortcuts/default-keyboard-shortcuts.html"
---

# Track groups, bus faders and the Mix output

A bus sums audio. Its fader gives VCA-style group level control while the source faders retain their relative settings.

1. In Multitrack choose `Multitrack > Tracks` and add a stereo bus track. Name it, then show **Inputs/Outputs** in the editor or **Mixer**.

2. Choose the bus in each member track’s **Output** menu. Route the bus to **Mix** (Master in older versions). Choose a hardware pair on Mix.

![Clip FX → track · Choose one rack position · Before or after fader · Bus sums tracks · Mix → hardware](./assets/diagram.svg)

3. Hold **⌘⇧** (Ctrl+Shift) while choosing an output to assign it to every audio track. For a subgroup change only its members. Soloing the bus solos its assigned tracks.

4. Clip effects feed the track. **FX Pre-Fader** puts its rack before sends and EQ. **Post-Fader** puts it after them, so track level can change the drive into a compressor.

5. Put shared compression on the bus for summed detection. A member’s separate send can bypass this bus and remain audible when the bus fader is down.
