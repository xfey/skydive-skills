---
name: unreal-engine-sequence-shots
title: "Master sequences, shots and layered subsequences"
description: "Separate editorial cuts from simultaneous animation or effects timelines."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Shots Track", "Master Sequence", "Subsequences", "Takes"]
sources:
  - title: "Epic Games · Sequences Shots and Takes in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/sequences-shots-and-takes-in-unreal-engine?application_version=5.5"
  - title: "Epic Games · Cinematic Subscequences Track in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-subscequences-track-in-unreal-engine?application_version=5.6"
---

# Master sequences, shots and layered subsequences

**Sequencer → + Track → Shots Track**

Separate editorial cuts from simultaneous animation or effects timelines.

- A Level Sequence with a Shots track serves as a master. Drag existing Level Sequences onto that row or use **+ Shot** to add sections.

- Drag a section body to reposition it. Trim either edge to change its exposed source range. Double-click to edit the child in context.

- Overlapping shots on higher rows take precedence. Use **Subsequences Track** for concurrent layers that should evaluate together.

![Shots / Cut in time · Subsequences / Layer · Takes / Alternatives](./assets/controls.svg)

- Open section **Properties**. Start Frame Offset skips source frames. Time Scale 2 advances two source seconds per parent second.

- Right-click a shot → **New Take** to branch its sequence asset. Switch takes from the shot menu. Two ordinary references to one asset share its edits.
