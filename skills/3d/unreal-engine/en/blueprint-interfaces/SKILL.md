---
name: unreal-engine-blueprint-interfaces
title: "Blueprint Interface signatures and message targets"
description: "Send a typed request to different Blueprint classes through a shared interface."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Blueprint Interface", "Implemented Interfaces", "Message"]
sources:
  - title: "Epic Games · Blueprint Interface in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprint-interface-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Implementing Blueprint Interfaces in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/implementing-blueprint-interfaces-in-unreal-engine?application_version=5.6"
---

# Blueprint Interface signatures and message targets

**Content Browser → Add → Blueprints → Blueprint Interface**

Send a typed request to different Blueprint classes through a shared interface.

- Name a function and define Inputs and Outputs in Details. An interface declares signatures. Implementation graphs and stored variables belong in receiving Blueprints.

- In each receiver open **Class Settings → Implemented Interfaces → Add**. Choose the interface and Compile.

- For a signature without outputs add the interface Event in Event Graph. For return values open the function under My Blueprint → Interfaces and wire the Return Node.

![Signature / Typed pins · Message / Dispatch · Target / Implementation](./assets/controls.svg)

- Drag from an object reference and select the function marked **Message** with the envelope icon. Connect Target and all required inputs.

- Messages silently skip non-implementing targets. Use **Does Implement Interface** before branching when a default return value would be ambiguous.
