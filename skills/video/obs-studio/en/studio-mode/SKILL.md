---
name: obs-studio-studio-mode
title: "Studio Mode and scene duplication"
description: "Stage layout changes in Preview, take them to Program and control which source edits remain shared."
app: obs-studio
app_name: "OBS Studio"
app_version: "30+"
category: video
lang: en
os: [macos, windows, linux]
tags: ["Studio Mode", "Preview", "Program", "Duplicate Scene"]
sources:
  - title: "OBS Studio Overview Guide"
    url: "https://obsproject.com/kb/obs-studio-overview"
  - title: "OBS Studio · frontend · en-US"
    url: "https://github.com/obsproject/obs-studio/blob/master/frontend/data/locale/en-US.ini"
---

# Studio Mode and scene duplication

`Controls > Studio Mode` separates the next composition from the live output. The two views can even show different states of the same scene.

1. Select a scene in `Scenes` to cue it in `Preview`. The stream and normal recording continue to follow `Program`.

2. In the gear menu between views enable `Duplicate Scene` before moving, cropping or hiding an item in the on-air scene. These are scene-item edits.

3. `Duplicate Sources` also isolates properties on supported sources and needs `Duplicate Scene` enabled. Capture and media sources can remain shared. Extra instances cost resources.

![B moves to Program while the previous output A returns to Preview](./assets/diagram.svg)

4. Click `Transition` for the selected transition or choose a preset under `Quick Transitions`. Drag the T-bar for manual progress with a compatible transition.

5. Enable `Swap Preview/Program Scenes After Transitioning` to put the previous output back in Preview for a return cut.
