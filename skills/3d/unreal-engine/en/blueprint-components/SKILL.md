---
name: unreal-engine-blueprint-components
title: "Blueprint component hierarchy and graph execution"
description: "Separate component defaults, construction-time updates and runtime events."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Blueprint Editor", "Components", "Construction Script", "Event Graph"]
sources:
  - title: "Epic Games · Blueprint Class Assets in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprint-class-assets-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Basic Components in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/basic-components-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Blueprint Variables in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprint-variables-in-unreal-engine?application_version=5.6"
---

# Blueprint component hierarchy and graph execution

**Content Browser → Add → Blueprint Class → Actor → Components → Add**

Separate component defaults, construction-time updates and runtime events.

- Add scene components and drag their rows onto the intended parent. The root sets the actor transform. Child Location, Rotation and Scale normally use parent space.

- In **Viewport** select a component to transform it or edit its defaults in Details. Drag a component row into a graph to create a reference.

- Use **Construction Script** for repeatable setup driven by editable properties. Moving an instance or editing a property can rerun it in the editor.

![Components / Parent · Construction / Rebuild · BeginPlay / Runtime](./assets/controls.svg)

- In **Event Graph** start runtime work at **Event BeginPlay**. White execution wires control order. Colored pins supply typed data and pure nodes evaluate when needed.

- Drag from a pin with **Context Sensitive** enabled to list compatible operations. Double-click a wire for a reroute node. ⌥+click (Alt+click) a pin to break links.
