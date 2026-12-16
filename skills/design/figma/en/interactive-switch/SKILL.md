---
name: figma-interactive-switch
title: "Interactive switch components that retain state"
description: "Connect two switch variants with Change to and control whether the selection persists between prototype screens."
app: figma
app_name: "Figma"
app_version: "2025+"
category: design
lang: en
os: [macos, windows]
tags: [interactive components, Change to, Smart animate, prototype, state management]
sources:
  - title: "Create interactive components with variants"
    url: "https://help.figma.com/hc/en-us/articles/360061175334-Create-interactive-components-with-variants"
  - title: "Design an interactive button component"
    url: "https://help.figma.com/hc/en-us/articles/20953528101783-Design-an-interactive-button-component"
  - title: "Smart animate layers between frames"
    url: "https://help.figma.com/hc/en-us/articles/360039818874-Smart-animate-layers-between-frames"
  - title: "State management for prototypes"
    url: "https://help.figma.com/hc/en-us/articles/14397859494295-State-management-for-prototypes"
---

# Interactive switch components that retain state

Put the interaction on the main variants. Every instance then has its own clickable switch, including instances on a settings screen.

1. In a regular **44 × 24** frame named **Switch**, place a **20 × 20** circle named **Thumb** at **X 2, Y 2**. Round the frame corners to **12**. Press **Option+Cmd+K** (Windows **Ctrl+Alt+K**) to create the component. Quick Actions **Cmd+K** (Windows **Ctrl+K**) also finds `Create component`.
2. Click `Add variant`. Rename `Property 1` to **State** and set the values to **Off** and **On**. In On, recolor the track and move Thumb to **X 22**. Keep both Thumb layers at the same depth.

![Switch geometry leaves a two-pixel inset at both ends](./assets/geometry.svg)

3. In `Prototype` drag the **Off** variant’s connection handle to **On**. Set `On click > Change to`, **Smart animate**, **Ease out**, **150 ms**. Wire **On** back to **Off** with the same settings.
4. Drag an instance from `Assets` into a screen. Duplicate the screen with **Cmd+D** (Windows **Ctrl+D**). Connect a separate Next button using `On click > Navigate to` and choose the duplicate.
5. Click `Present`, turn the switch on and advance. Matching instance names and parent paths carry the state forward. For a fresh form, enable `Reset component state` on the navigation interaction to restore the destination’s canvas defaults.

![Bidirectional switch connections and the two outcomes of screen navigation](./assets/connections.svg)
