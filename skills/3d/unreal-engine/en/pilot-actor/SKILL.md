---
name: unreal-engine-pilot-actor
title: "Pilot an actor through the viewport"
description: "Frame through a camera or position a light while looking along its axis."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Pilot Actor", "Camera View", "Realtime"]
sources:
  - title: "Epic Games · Viewport Toolbar"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/viewport-toolbar?application_version=5.6"
  - title: "Epic Games · Cinematic Cameras in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-cameras-in-unreal-engine?application_version=5.5"
---

# Pilot an actor through the viewport

**Level viewport → Camera Options → Pilot [selected actor]**

Frame through a camera or position a light while looking along its axis.

- Select the actor and press **⇧⌘P (Ctrl+Shift+P)**. The pilot indicator names the actor attached to this viewport.

- Use RMB and W/A/S/D to fly. Watch **Details → Transform** change as navigation writes location and rotation back to the actor.

- For cameras, toggle **Exact Camera View** in the pilot controls to preview camera settings and aspect constraints while composing.

![Pilot / Bind view · Fly / Write transform · Stop / Keep pose](./assets/controls.svg)

- If Sequencer locks the viewport to Camera Cuts, release that lock before positioning another actor. Auto Key can record changes on bound tracks.

- Click **Stop Piloting Actor** to leave the actor in place. A selected camera's picture-in-picture preview allows independent editor navigation.
