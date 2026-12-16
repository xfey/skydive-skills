---
name: unreal-engine-level-instances
title: "Reusable Level Instances, packed actors and OFPA"
description: "Choose the editing boundary for repeated assemblies and the storage boundary for collaborators."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Level Instance", "Packed Level Actor", "OFPA"]
sources:
  - title: "Epic Games · Level Instancing in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/level-instancing-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · One File Per Actor in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/one-file-per-actor-in-unreal-engine?application_version=5.6"
---

# Reusable Level Instances, packed actors and OFPA

**Select actors → right-click → Level → Create Level Instance**

Choose the editing boundary for repeated assemblies and the storage boundary for collaborators.

- Use a **Level Instance** for a reusable collection of actors. Pick **Center Min Z** for a base pivot or **Pivot Actor** to anchor it to one member.

- Save the new level. Enter **Edit** on an instance, change its contents and commit changes to propagate them to other copies. Instance transforms stay independent.

- **Create Packed Level Actor** builds a Blueprint optimized for dense static mesh assemblies. Large combined bounds can keep the whole packed actor resident.

![Instance / Shared edit · Pivot / Placement · OFPA / Separate files](./assets/controls.svg)

- World Partition enables **One File Per Actor** by default. For a conventional level choose Window → World Settings → World → **Use External Actors** and confirm conversion.

- Convert loaded sublevels individually. External editor packages reduce map file contention. Cooking embeds actor data back into levels.
