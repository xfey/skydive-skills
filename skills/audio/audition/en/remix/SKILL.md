---
name: audition-remix
title: "Remix duration and transition matching"
description: "Rearrange musical sections, constrain edit density and use stretching only for the final duration difference."
app: audition
app_name: "Adobe Audition"
app_version: "2026"
category: audio
lang: en
os: [macos, windows]
tags: ["Remix", "Target Duration", "Timbre", "Harmonic"]
sources:
  - title: "Creating remix in a multitrack session | Audition"
    url: "https://helpx.adobe.com/audition/desktop/mixing-multitrack-sessions/creating-remix.html"
  - title: "Understand editing audio and using essential sound panel | Audition"
    url: "https://helpx.adobe.com/audition/desktop/editing-audio-files/essential-sound-panel.html"
---

# Remix duration and transition matching

Remix looks for compatible musical joins. The result can land near the target while retaining the beat.

1. Select a multitrack music clip and choose `Clip > Remix > Enable Remix`. Wait for analysis before dragging an edge handle.

2. In `Properties > Remix` enter **Target Duration**. Under **Advanced** use **Maximum Slack** to bound the allowed error.

![Analysis · Beat-aligned sections · Remix · Reorder or skip sections · Exact duration · Stretch the difference](./assets/diagram.svg)

3. Move **Edit Length** toward **Short** for more joins or **Long** for longer phrases. **Minimum Loop** sets the shortest reusable segment in beats.

4. Under **Features**, favor **Timbre** for similar sound textures or **Harmonic** for melodic and chord continuity.

5. Enable **Stretch to Exact Duration** for a fixed endpoint. `Clip > Remix > Revert Remix` restores the original arrangement.
