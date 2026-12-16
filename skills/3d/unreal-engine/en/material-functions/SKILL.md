---
name: unreal-engine-material-functions
title: "Reusable Material Functions and global collections"
description: "Share graph logic with function pins and synchronize values across separate materials."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Material Function", "CollectionParameter", "MPC"]
sources:
  - title: "Epic Games · Creating and Using Material Functions in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-and-using-material-functions-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · Using Material Parameter Collections in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/using-material-parameter-collections-in-unreal-engine?application_version=5.6"
---

# Reusable Material Functions and global collections

**Content Browser → Add → Material → Material Function or Material Parameter Collection**

Share graph logic with function pins and synchronize values across separate materials.

- In a function connect **FunctionInput** through expressions to **FunctionOutput**. Name each pin and match its input type to the caller.

- Set a preview value and enable **Use Preview Value as Default** for optional input. Drag the function asset into a material to call it.

- Applying function edits updates dependent materials. Deleting an output used by callers can disconnect those graphs.

![Function / Input → output · Collection / One value · Materials / Many readers](./assets/controls.svg)

- In a **Material Parameter Collection** add named Scalar or Vector Parameters. In each graph add **CollectionParameter** and select Collection and Parameter Name.

- In Blueprint use the collection version of **Set Scalar Parameter Value** or **Set Vector Parameter Value**. All readers in that world receive the change. Use a dynamic instance for per-object values.
