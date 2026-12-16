---
name: blender-geometry-nodes-repeat-zone
title: "Geometry Nodes Repeat Zone iterations and accumulators"
description: "Pass geometry and values through successive iterations and separate the current result from accumulated copies."
app: blender
app_name: "Blender"
app_version: "4.5 LTS / 5.0"
category: 3d
lang: en
os: [macos, windows, linux]
tags: ["Geometry Nodes", "Repeat Zone", "Iterations", "Join Geometry"]
sources:
  - title: "Blender 4.5 · Repeat Zone"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/utilities/repeat_zone.html"
  - title: "Blender 4.5 · Transform Geometry Node"
    url: "https://docs.blender.org/manual/en/4.5/modeling/geometry_nodes/geometry/operations/transform_geometry.html"
---

# Geometry Nodes Repeat Zone iterations and accumulators

Repeat runs within one evaluation. It starts from the initial sockets each time the graph evaluates.

- In the Geometry Node Editor use **Shift+A** and search **Repeat Zone**. Connect geometry to **Repeat Input** and route **Repeat Output** to Group Output.

- Set **Iterations** to N. Inside the zone **Iteration** starts at 0 and ends at N−1. Zero repetitions return the initial values.

- Insert **Transform Geometry** between the paired geometry sockets. Translation X = **0.1 m** per pass yields **0.5 m** after five iterations with no other transforms.

![Separate loop items](./assets/controls.svg)

- For a history of copies add a second geometry item at the blank socket. Feed the transformed current item back to the first output and **Join Geometry** of the prior accumulator and current result to the second.

- Start the accumulator empty for N copies or with the original for N+1. Transforming the entire accumulator and joining it to itself doubles geometry every iteration.
