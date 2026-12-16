---
name: unreal-engine-niagara-stack
title: "Niagara emitter stacks and particle lifetime"
description: "Place modules in the execution group that owns their timing and attributes."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Niagara System", "Emitter Update", "Particle Spawn", "Renderer"]
sources:
  - title: "Epic Games · Overview of Niagara Effects for Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-niagara-effects-for-unreal-engine?application_version=5.5"
  - title: "Epic Games · Creating Visual Effects in Niagara for Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-visual-effects-in-niagara-for-unreal-engine?application_version=5.5"
---

# Niagara emitter stacks and particle lifetime

**Content Browser → Add → FX → Niagara System → open → System Overview**

Place modules in the execution group that owns their timing and attributes.

- Add an emitter from a template and select its stack. System groups affect the entire effect. Emitter groups run once per emitter instance or update.

- In **Emitter Update** add **Spawn Rate** for particles per second or **Spawn Burst Instantaneous** for a count at a specified emitter time.

- In **Particle Spawn → Initialize Particle** set Lifetime, Color and Sprite Size. Add Shape Location and velocity modules for initial conditions.

![Emitter / Rate · Spawn / Initialize · Update / Age 0–1](./assets/controls.svg)

- Under **Particle Update** place forces above **Solve Forces and Velocity**. Drive Scale Color with normalized age from 0 at birth to 1 at death.

- In **Render** choose Sprite, Mesh or Ribbon Renderer. Match material usage and attribute bindings. At steady rate the live count is approximately rate × mean lifetime.
