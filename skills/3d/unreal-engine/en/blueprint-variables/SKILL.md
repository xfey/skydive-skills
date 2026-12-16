---
name: unreal-engine-blueprint-variables
title: "Blueprint defaults, instance edits and spawn pins"
description: "Choose where a variable receives its initial value and how it is overridden."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Instance Editable", "Expose on Spawn", "Class Defaults"]
sources:
  - title: "Epic Games · Blueprint Variables in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprint-variables-in-unreal-engine?application_version=5.6"
---

# Blueprint defaults, instance edits and spawn pins

**Blueprint Editor → My Blueprint → Variables → + → Details**

Choose where a variable receives its initial value and how it is overridden.

- Select Variable Type and container. Object Reference stores an instance. Class Reference picks a class to spawn. Compile to edit the Default Value.

- Drag a variable into a graph with **⌘ (Ctrl)** to Get or **⌥ (Alt)** to Set. A Set node writes when its execution input runs.

- Enable **Instance Editable** or open the eye beside the variable. Compile and select a placed actor to override that field in Details.

![Default / Class · Override / Instance · Spawn / Input pin](./assets/controls.svg)

- Enable **Expose on Spawn** alongside Instance Editable. Compile, select the concrete class on **Spawn Actor from Class** and refresh the node if its new input is missing.

- Spawn pin inputs are available during construction. Class Defaults supply unmodified values. Use the reset arrow on a placed instance to resume inheritance.
