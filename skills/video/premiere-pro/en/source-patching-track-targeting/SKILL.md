---
name: premiere-pro-source-patching-track-targeting
title: "Source Patching and Track Targeting: Routing, Navigation and Match Frame"
description: "Route source components independently of the tracks used for edit navigation and frame lookup."
app: premiere-pro
app_name: "Adobe Premiere Pro"
app_version: "2026"
category: video
lang: en
os: [macos, windows]
tags: ["source patching", "track targeting", "Match Frame", "insert"]
sources:
  - title: "Add media to timeline using Source Patching in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/add-media-to-the-timeline-using-source-patching.html"
  - title: "Use track targeting in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/edit-projects/intro-to-editing/work-with-clips-on-the-timeline-using-track-targeting.html"
  - title: "Match frames in Premiere"
    url: "https://helpx.adobe.com/premiere/desktop/render-and-export/render-sequences-for-playback/match-a-frame-with-its-source.html"
---

# Source Patching and Track Targeting: Routing, Navigation and Match Frame

The two V1/A1 columns have different jobs. The left column represents loaded source components. The right column selects sequence tracks for commands.

1. Double-click a Project clip to load **Source Monitor**. Mark **I / O**. The available source patches reflect its video and audio channels.

2. Drag a left patch vertically to route it. Click to disable a component. For picture only, move source V1 to the desired video row and turn off all source audio patches.

3. Press **,** for **Insert** or **.** for **Overwrite**. Both use patches. **Sync Lock** controls which other tracks follow an insertion.

![Source routing and sequence commands](./assets/controls.svg)

4. Press **Shift+3** for the timeline and enable right-column targets. **↑ / ↓** navigate edit points on those tracks. Target only the relevant rows to skip unrelated edits.

5. Press **F** for **Match Frame**. With multiple video targets, the uppermost targeted clip at the playhead supplies the frame. Disable higher targets to reach lower layers.
