---
name: reaper-mouse-modifiers
title: "Mouse Modifier contexts and gestures"
description: "Change one hit zone and gesture while keeping adjacent item and arrange behaviors intact."
app: reaper
app_name: "REAPER"
app_version: "7.x"
category: audio
lang: en
os: [macos, windows, linux]
tags: ["Mouse Modifiers", "Context", "Drag", "Mousemap"]
sources:
  - title: "Cockos · REAPER User Guide 7.86 · p. 310"
    url: "https://www.reaper.fm/userguide/ReaperUserGuide786c.pdf#page=310"
  - title: "REAPER Videos · The Best Mouse Modifiers - You Didn't Know - Part 1"
    url: "https://www.reaper.fm/videos.php#miPeqs0m3rM"
---

# Mouse Modifier contexts and gestures

1. Open `Preferences > Editing Behavior > Mouse Modifiers`. The `Context` selectors identify both the target under the pointer and the gesture being edited.

2. Compare `Media item` with `Media item edge` under `left drag`. By default **⌥** (**Alt**) slips the body but stretches from an edge.

3. For area selection choose `Arrange view` and `right drag`. Locate the modifier assigned to `Select razor edit area`. The context for moving an existing rectangle is separate.

![Same modifier, different target](./assets/diagram.svg)

4. Double-click a modifier row to choose a behavior and any variants such as ignoring snap. Changing the default row also changes the unmodified gesture.

5. For supported click contexts choose `Action list…` to assign a command or custom action. Drag contexts offer continuous mouse behaviors. Click `Apply`.

6. Use `Import/Export` to save a mousemap before remapping. Restore defaults for the current context to reset just that group of assignments.
