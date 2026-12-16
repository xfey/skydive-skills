---
name: unreal-engine-widget-input
title: "Widget creation, input modes and focus return"
description: "Display a Widget Blueprint, route keyboard input and restore gameplay control on close."
app: unreal-engine
app_name: "Unreal Engine Editor"
app_version: "5.4–5.6"
category: 3d
lang: en
os: [macos, windows]
tags: ["Create Widget", "Add to Viewport", "Set Input Mode", "Remove from Parent"]
sources:
  - title: "Epic Games · Creating Widgets in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-widgets-in-unreal-engine?application_version=5.6"
  - title: "Epic Games · Driving UI Updates with Events in Unreal Engine"
    url: "https://dev.epicgames.com/documentation/en-us/unreal-engine/driving-ui-updates-with-events-in-unreal-engine?application_version=5.6"
---

# Widget creation, input modes and focus return

**Player Controller Blueprint → Event Graph → Create Widget**

Display a Widget Blueprint, route keyboard input and restore gameplay control on close.

- Set **Class** to the Widget Blueprint and **Owning Player** to the local controller. Promote Return Value to a variable for updates and removal.

- Call **Add to Viewport** on that instance. Its ZOrder compares top-level widgets. For split-screen use **Add to Player Screen** to constrain it to the owning player's area.

- Choose **Set Input Mode Game and UI** to give UI first chance at input, or UI Only for exclusive navigation. Set Widget to Focus to a focusable control and Show Mouse Cursor when needed.

![Create / Instance · Viewport / Z order · Input / UI or game](./assets/controls.svg)

- Select a button in Designer → Details → Events → **On Clicked**. Use the generated graph event to update properties or notify a bound listener.

- Call **Remove from Parent** on the stored widget. Restore **Set Input Mode Game Only** and the previous cursor setting when returning to gameplay.
