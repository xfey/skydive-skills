---
name: unity-input-actions
title: "Input Action Assets, composite bindings and schemes"
description: "Organize input by context, combine directional keys and filter bindings by device scheme."
app: unity
app_name: "Unity Editor"
app_version: "Unity 6.0 (6000.0)"
category: 3d
lang: en
os: [macos, windows]
tags: ["Input System", "Action Maps", "Bindings", "Control Schemes"]
sources:
  - title: "Input System 1.11 · Configuring Input"
    url: "https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/ActionsEditor.html"
  - title: "Input System 1.11 · Project-Wide Actions"
    url: "https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/ProjectWideActions.html"
  - title: "Input System 1.11 · Input Bindings"
    url: "https://docs.unity3d.com/Packages/com.unity.inputsystem@1.11/manual/ActionBindings.html"
---

# Input Action Assets, composite bindings and schemes

**Edit → Project Settings → Input System Package**

Organize input by context, combine directional keys and filter bindings by device scheme.

- With Input System installed, create or assign project-wide actions here. Double-click a separate **.inputactions** asset to edit just that asset.

- Use **Action Maps → +** to separate contexts such as UI and movement. Select a map before adding actions in the middle column.

- Choose **Button** for presses, **Value** for a changing value with control disambiguation or **Pass Through** to report changes from multiple bound controls.

![Map Action context · Vector2 Composite keys · Scheme Device group](./assets/controls.svg)

- For **Value → Vector2** use the action's **+ → Add 2D Vector Composite**. Expand Up, Down, Left and Right, then choose **Path → Listen** for each key.

- Bind a stick separately to the same action. **Processors** transform values, for example Stick Deadzone. **Interactions** such as Hold change triggering.

- Create **Control Schemes** with required devices and assign bindings to groups. Choose **Save Asset** if Auto-Save is off. A scheme filter can hide other bindings.
