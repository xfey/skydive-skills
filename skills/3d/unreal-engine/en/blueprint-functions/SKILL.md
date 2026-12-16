---
name: unreal-engine-blueprint-functions
title: "Blueprint functions, macros and collapsed graphs"
description: "Choose a callable function, an expanded macro or a local nested graph."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Blueprint Function", "Macro", "Pure", "Collapse Nodes"]
sources:
  - title: "Epic Games · Functions in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/functions-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Macros in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/macros-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Graph Editor for the Blueprints Visual Scripting Editor in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/graph-editor-for-the-blueprints-visual-scripting-editor-in-unreal-engine?application_version=5.6"
---

# Blueprint functions, macros and collapsed graphs

**Blueprint Editor → My Blueprint → Functions or Macros → +**

Choose a callable function, an expanded macro or a local nested graph.

- For existing logic select connected nodes and right-click → **Collapse to Function**. Crossing wires become inputs and outputs. Name the resulting pins in Details.

- A function has one execution entry and must return synchronously. Add typed outputs and connect Return Node. Keep Delay and other latent execution in a supported event graph.

- Enable **Pure** for a calculation without side effects. The call has data pins only and can be evaluated again for another consumer. Store expensive results for reuse.

![Function / Call · Macro / Exit pins · Collapse / Local graph](./assets/controls.svg)

- In a **Macro** select the tunnel nodes and add execution or data pins. Multiple execution outputs support branching. Each use expands its own copy at compile time.

- For layout alone choose **Collapse Nodes**. Double-click to enter the nested graph or right-click → **Expand Node** to restore its nodes to the parent graph.
