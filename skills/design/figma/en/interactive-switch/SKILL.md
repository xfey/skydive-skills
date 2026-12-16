---
name: figma-interactive-switch
title: "Interactive variants, Change to and state retention"
description: "Connect variants inside a component set and control when navigation preserves or resets instance state."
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

# Interactive variants, Change to and state retention

Variant interactions belong to the main component set. Each placed instance responds independently during playback.

- **Create component** with **Option+Cmd+K** (Windows **Ctrl+Alt+K**) or Quick Actions **Cmd+K** (Windows **Ctrl+K**). Click **Add variant**, rename **Property 1** to **State** and assign distinct values.

- **Smart animate** matches nested names and paths. Change position or fill in the target variant without renaming its children.

![Two variant states use the same layer at different X positions](./assets/geometry.svg)

- **Prototype → On click → Change to** targets another variant in the same set. Add a reverse connection for a two-way interaction. Choose **Instant** or set easing and duration for **Smart animate**.

- **Navigate to** can carry state across frames. Use instances of the same component with matching names and parent paths. Check the match by hovering in **Prototype**.

- **Reset component state** on the navigation interaction restores the destination’s authored state. Turn it off to allow matching instances to share state.

![Change to controls local state while navigation sets the reset policy](./assets/connections.svg)
