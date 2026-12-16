---
name: unity-shader-properties
title: "Shader Graph Blackboard properties and Sub Graphs"
description: "Expose material inputs and turn repeating node chains into typed, reusable ports."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Shader Graph", "Blackboard", "Sub Graph", "Exposed"]
sources:
  - title: "Shader Graph 17 · Blackboard"
    url: "https://docs.unity3d.com/Packages/com.unity.shadergraph@17.0/manual/Blackboard.html"
  - title: "Shader Graph 17 · Create a Sub Graph"
    url: "https://docs.unity3d.com/Packages/com.unity.shadergraph@17.0/manual/Create-Sub-Graph.html"
---

# Shader Graph Blackboard properties and Sub Graphs

**Assets → Create → Shader Graph → URP → Lit Shader Graph**

Expose material inputs and turn repeating node chains into typed, reusable ports.

- Double-click the asset. Show **Blackboard** and **Graph Inspector** from the graph toolbar.

- Use **Blackboard → +** for Color or Float. Select the property to set its default, display name and internal **Reference**.

- Enable **Exposed** for per-material editing. Drag the property onto the canvas to instantiate a node. Reuse that property to share one value.

![Blackboard Color input · Multiply RGB × Tint · Sub Graph Reusable ports](./assets/controls.svg)

- Press **Space** to add **Multiply**. Connect a sampled RGB and tint Color, then wire the product to **Fragment → Base Color**.

- Select processing nodes, right-click **Convert To Sub-graph** and save. Cross-boundary connections become ports on the replacement node.

- Open the Sub Graph, name inputs in Blackboard and define outputs on **Output**. Save and drag the asset into another compatible graph.
