---
name: unity-scene-navigation
title: "Scene focus, orbit and Flythrough"
description: "Set the orbit center, follow a moving selection and change flight speed without moving a scene Camera."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Scene View", "Flythrough", "Frame Selected"]
sources:
  - title: "Unity 6 · Scene view navigation"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/SceneViewNavigation.html"
  - title: "Unity 6 · Scene Camera reference"
    url: "https://docs.unity3d.com/6000.0/Documentation/Manual/SceneViewCamera.html"
---

# Scene focus, orbit and Flythrough

**Window → General → Scene** · **F**

Set the orbit center, follow a moving selection and change flight speed without moving a scene Camera.

- Select in Hierarchy, hover Scene and press **F** (Edit → Frame Selected). Framing also resets the orbit center.

- Use **Shift+F** (Lock View to Selected) to follow a moving pivot. Select another object and frame it to change targets.

- **Q** switches to View. Middle-drag pans, **Option** (Alt) + left-drag orbits, and **Option** (Alt) + right-drag zooms.

![F Frame pivot · Option (Alt) Orbit · RMB + WASD Fly](./assets/controls.svg)

- Click an Orientation cone to look along its axis. Click the center cube to switch Perspective/Orthographic. Unlock the padlock if orbit is blocked.

- In **Perspective**, hold the right mouse button to look around. **W/S** travel forward/back, **A/D** strafe and **Q/E** descend/ascend.

- Scroll during flight to change speed or hold **Shift** for a burst. In 2D, right-drag pans and Flythrough is unavailable.
