---
name: unreal-engine-viewport-navigation
title: "Viewport flight, orbit and camera bookmarks"
description: "Move between precise framing and long-distance navigation without moving scene actors."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Viewport", "Camera Speed", "Bookmarks"]
sources:
  - title: "Epic Games · Viewport Controls in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/viewport-controls-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Viewport Toolbar"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/viewport-toolbar?application_version=5.6"
---

# Viewport flight, orbit and camera bookmarks

**Level Editor → Perspective viewport → Camera Speed**

Move between precise framing and long-distance navigation without moving scene actors.

- Hold RMB to look around. With it held, fly with W/A/S/D and descend or rise with Q/E. Scroll to adjust movement speed during flight.

- Open the camera speed control for a base speed. Increase **Speed Scalar** for large worlds or lower it for close work. In 5.6, Distance Based Camera Speed scales navigation with distance to the point of interest.

- Select an actor and press **F** to frame it. Drag with ⌥ (Alt) and LMB to orbit that point, MMB to pan or RMB to dolly.

![F / Orbit · RMB + wheel / Speed · 0–9 / Recall](./assets/controls.svg)

- Choose **Camera Options → Bookmarks → Set Bookmark** or press **⌘+0–9 (Ctrl+0–9)** to store the view. Press the number alone to recall it.

- Setting an occupied slot replaces that viewpoint. To keep two views visible, split the viewport layout and navigate each pane independently.

- **G** toggles Game View to hide editor helpers. **⌘R (Ctrl+R)** toggles Realtime in the active viewport. Inspect these bindings under Editor Preferences → Keyboard Shortcuts.
