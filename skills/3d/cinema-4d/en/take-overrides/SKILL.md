---
name: cinema-4d-take-overrides
title: "Main Take inheritance and child overrides"
description: "Store local parameter changes in a child while shared values continue to follow its ancestors."
app: cinema-4d
app_name: "Cinema 4D"
app_version: "2024–2026"
category: 3d
lang: en
os: [macos, windows]
tags: ["Take Manager", "Take Tree", "Override Tree", "Camera"]
sources:
  - title: "Cinema 4D 2026 · The Take Manager"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/54507.html"
  - title: "Cinema 4D 2026 · Takes"
    url: "https://help.maxon.net/c4d/2026/en-us/Content/html/PREFSTAKE-PREF_TAKE_MAIN_GROUP.html"
---

# Main Take inheritance and child overrides

Store local parameter changes in a child while shared values continue to follow its ancestors.

- Open **⇧C → Take Manager**. Set common parameters on Main. Right-click a parent and choose **New Child Take**. Activate the child before creating an override.

- For manual control right-click a parameter name in Attribute Manager and choose **Override**, or drag that parameter into the Take Manager. Edit the unlocked value.

![Take Tree (Inherited values) → Override Tree (Local changes) → Camera (Per take)](./assets/controls.svg)

- **Auto Take** creates overrides as parameters change. Turn it off after the intended edits. In Override Tree remove an override to restore inheritance. Typing the parent value leaves a local override.

- If A overrides Main, child A1 inherits A until it overrides the same parameter. Use Camera and Render Settings columns for output-specific choices without duplicating the scene.
