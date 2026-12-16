---
name: unreal-engine-data-layers
title: "Editor and Runtime Data Layer states"
description: "Control membership, editor visibility and runtime activation separately."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Data Layers Outliner", "Runtime", "Activated"]
sources:
  - title: "Epic Games · World Partition - Data Layers in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-data-layers-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · World Partition in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/world-partition-in-unreal-engine?application_version=5.6"
---

# Editor and Runtime Data Layer states

**Content Browser → Add → Miscellaneous → Data Layer**

Control membership, editor visibility and runtime activation separately.

- Open the asset and set **Data Layer Type**. Editor layers organize authoring. Runtime layers also support state changes during play.

- Drag the asset into **Window → World Partition → Data Layers Outliner**. The resulting instance stores world-specific settings.

- Select actors, right-click the layer → **Add Selected Actors to Selected Data Layers**. Inspect membership under the actor's Data Layers in Details.

![Unloaded / Released · Loaded / Hidden · Activated / Visible](./assets/controls.svg)

- The eye hides loaded contents. The editor loading checkbox controls residency. For Runtime instances choose **Initial Runtime State** separately.

- Use **Set Data Layer Instance Runtime State** in Blueprint. Unloaded releases content, Loaded prepares it hidden and Activated makes it visible subject to parent state and spatial streaming.

- During Play, enter `wp.Runtime.ToggleDrawDataLayers` to display layer states. Compare these with the Outliner’s editor loading flags.
