---
name: unreal-engine-project-maps
title: "Startup maps, GameMode defaults and level overrides"
description: "Resolve differences between editor startup, Play In Editor and packaged startup."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Maps & Modes", "Game Default Map", "GameMode Override"]
sources:
  - title: "Epic Games · Project Section of the Unreal Engine Project Settings"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/project-section-of-the-unreal-engine-project-settings?application_version=5.6"
  - title: "Epic Games · Rendering Settings in the Unreal Engine Project Settings"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/rendering-settings-in-the-unreal-engine-project-settings?application_version=5.6"
---

# Startup maps, GameMode defaults and level overrides

**Edit → Project Settings → Project → Maps & Modes**

Resolve differences between editor startup, Play In Editor and packaged startup.

- **Editor Startup Map** opens when the editor launches normally. **Game Default Map** is the fallback for game startup without an explicit map.

- Set **Default GameMode** and expand Selected GameMode to inspect Default Pawn Class, Player Controller Class and HUD Class.

- Open **Window → World Settings → Game Mode → GameMode Override** for a per-level choice. None inherits the project setting. Save the level after changing the override.

![Startup / Map · GameMode / Override · PIE / Spawn point](./assets/controls.svg)

- In the Play dropdown choose **Default Player Start** or **Current Camera Location**. PIE usually runs the loaded level even if the Game Default Map differs.

- Under **Project → Packaging** include required maps in the cook list when using an explicit map set. Check dynamically opened maps separately from direct dependencies.
