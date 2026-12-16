---
name: unreal-engine-sequence-bindings
title: "Level Sequence bindings and actor lifetime"
description: "Animate existing level actors or let Sequencer manage temporary ones."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Level Sequence", "Possessable", "Spawnable"]
sources:
  - title: "Epic Games · Cinematic Actor Tracks in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-actor-tracks-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · Spawn Temporary Actors in Unreal Engine Cinematics"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/spawn-temporary-actors-in-unreal-engine-cinematics?application_version=5.5"
---

# Level Sequence bindings and actor lifetime

**Level Editor → Cinematics → Add Level Sequence → save**

Animate existing level actors or let Sequencer manage temporary ones.

- Open the Level Sequence asset to edit its timeline. The Level Sequence Actor in the level points to the asset and holds playback settings such as **Auto Play**.

- Drag an actor from the Outliner into Sequencer. This **Possessable** references the existing level actor. Expand its binding to add component or property tracks.

- Drag a compatible asset from Content Browser into Sequencer for a **Spawnable**. Its lightning icon marks sequence-owned spawning. Key the Spawned track to change its lifetime.

![Possess / Existing · Spawned / Key lifetime · Playback / Active range](./assets/controls.svg)

- Right-click a binding → **Convert to Spawnable** transfers ownership and removes the original level actor. **Convert to Possessable** creates a persistent actor.

- For a red missing binding, select the replacement in the level and use **Assign Actor** on the binding. Check component tracks whose names differ.
